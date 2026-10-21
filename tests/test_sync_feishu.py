import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "sync_feishu.py"
SPEC = importlib.util.spec_from_file_location("sync_feishu", SCRIPT)
sync_feishu = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync_feishu)


class FeishuSyncTests(unittest.TestCase):
    def test_search_metadata_for_wiki_resource(self):
        item = {
            "entity_type": "WIKI",
            "result_meta": {
                "doc_types": "SHEET",
                "update_time": 1792555099,
                "url": "https://example.feishu.cn/wiki/abc",
            },
            "title_highlighted": "雪原&amp;沙漠",
        }
        with patch.object(sync_feishu, "call_cli") as cli:
            info = sync_feishu.source_info("fake-cli", item)
        self.assertEqual(info, ("https://example.feishu.cn/wiki/abc", "sheet", "雪原&沙漠", "1792555099"))
        cli.assert_not_called()

    def test_search_all_follows_every_page_and_deduplicates(self):
        pages = [
            {"results": [{"url": "https://example/docx/1"}], "has_more": True, "page_token": "next"},
            {"results": [{"url": "https://example/docx/1"}, {"url": "https://example/docx/2"}], "has_more": False},
        ]
        with patch.object(sync_feishu, "call_cli", side_effect=pages) as cli:
            items = sync_feishu.search_all("fake-cli")
        self.assertEqual(len(items), 2)
        self.assertIn("next", cli.call_args_list[1].args)

    def test_local_changes_are_preserved_with_separate_incoming_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            dest = root / "麦琪的花园项目"
            dest.mkdir()
            url = "https://example/docx/abc"
            name = sync_feishu.filename("Test", url, "md")
            (dest / name).write_text("local edit", encoding="utf-8")

            def fake_export(_cli, _url, _kind, fmt, temporary):
                output = temporary / ("export." + fmt)
                output.write_text("remote edit", encoding="utf-8")
                return output

            with patch.multiple(sync_feishu, ROOT=root, DEST=dest, MANIFEST=dest / ".sync-manifest.json"), \
                 patch.object(sync_feishu, "source_info", return_value=(url, "docx", "Test", "2")), \
                 patch.object(sync_feishu, "export", side_effect=fake_export):
                code = sync_feishu.sync("fake-cli", [{"title": "Test"}])
            self.assertEqual(code, 0)
            self.assertEqual((dest / name).read_text(encoding="utf-8"), "local edit")
            self.assertEqual((dest / "_incoming" / name).read_text(encoding="utf-8"), "remote edit")

    def test_renamed_document_replaces_only_its_previous_exports(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            dest = root / "麦琪的花园项目"
            dest.mkdir()
            url = "https://example/docx/abc"
            old_names = [sync_feishu.filename("Old", url, extension) for extension in ("md", "docx")]
            for name in old_names:
                (dest / name).write_text("old", encoding="utf-8")
            key = sync_feishu.hashlib.sha256(url.encode("utf-8")).hexdigest()
            manifest = {key: {"edited": "1", "files": {name: sync_feishu.sha256(dest / name) for name in old_names}}}
            (dest / ".sync-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            def fake_export(_cli, _url, _kind, fmt, temporary):
                output = temporary / ("export." + fmt)
                output.write_text("new", encoding="utf-8")
                return output

            with patch.multiple(sync_feishu, ROOT=root, DEST=dest, MANIFEST=dest / ".sync-manifest.json"), \
                 patch.object(sync_feishu, "source_info", return_value=(url, "docx", "New", "2")), \
                 patch.object(sync_feishu, "export", side_effect=fake_export):
                code = sync_feishu.sync("fake-cli", [{"title": "New"}])
            self.assertEqual(code, 0)
            self.assertTrue(all(not (dest / name).exists() for name in old_names))
            self.assertTrue(all((dest / sync_feishu.filename("New", url, extension)).read_text(encoding="utf-8") == "new"
                                for extension in ("md", "docx")))

    def test_localize_markdown_downloads_images_and_whiteboards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            text = "![图](https://feishu.cn/file/Image123)\n<whiteboard token=\"Board456\"></whiteboard>"

            def fake_download(_cli, token, media_type, temporary):
                path = temporary / f"{media_type}-{token}.jpg"
                path.write_bytes(token.encode("ascii"))
                return path

            with patch.object(sync_feishu, "download_media", side_effect=fake_download):
                result, assets = sync_feishu.localize_markdown("fake-cli", text, "abcdef123456", root)
            self.assertIn("![图](_assets/abcdef123456/media-Image123.jpg)", result)
            self.assertIn("![画板](_assets/abcdef123456/whiteboard-Board456.jpg)", result)
            self.assertEqual(len(assets), 2)

    def test_unchanged_export_localizes_existing_markdown(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            dest = root / "麦琪的花园项目"
            dest.mkdir()
            url = "https://example/docx/abc"
            names = [sync_feishu.filename("Test", url, ext) for ext in ("md", "docx")]
            (dest / names[0]).write_text("![图](https://feishu.cn/file/Image123)", encoding="utf-8")
            (dest / names[1]).write_bytes(b"word")
            key = sync_feishu.hashlib.sha256(url.encode("utf-8")).hexdigest()
            manifest = {key: {"edited": "1", "files": {name: sync_feishu.sha256(dest / name) for name in names}}}
            (dest / ".sync-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

            def fake_download(_cli, token, media_type, temporary):
                path = temporary / f"{media_type}-{token}.jpg"
                path.write_bytes(b"image")
                return path

            with patch.multiple(sync_feishu, ROOT=root, DEST=dest, MANIFEST=dest / ".sync-manifest.json"), \
                 patch.object(sync_feishu, "source_info", return_value=(url, "docx", "Test", "1")), \
                 patch.object(sync_feishu, "download_media", side_effect=fake_download), \
                 patch.object(sync_feishu, "export") as export:
                code = sync_feishu.sync("fake-cli", [{"title": "Test"}])
            self.assertEqual(code, 0)
            export.assert_not_called()
            self.assertTrue((dest / "_assets" / key[:12] / "media-Image123.jpg").exists())
            self.assertIn("_assets/", (dest / names[0]).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
