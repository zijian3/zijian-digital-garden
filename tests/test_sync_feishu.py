from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile


TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import organize_feishu
import sync_feishu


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

    def test_localize_markdown_downloads_images_and_whiteboards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = "![图](https://feishu.cn/file/Image123)\n<whiteboard token=\"Board456\"></whiteboard>"

            def fake_download(_cli, token, media_type, temporary):
                path = temporary / f"{media_type}-{token}.jpg"
                path.write_bytes(token.encode("ascii"))
                return path

            with patch.object(sync_feishu, "download_media", side_effect=fake_download):
                result, assets = sync_feishu.localize_markdown("fake-cli", source, "abcdef123456", root)
            self.assertIn("![图](_assets/abcdef123456/media-Image123.jpg)", result)
            self.assertIn("![画板](_assets/abcdef123456/whiteboard-Board456.jpg)", result)
            self.assertEqual(len(assets), 2)

    def test_sync_keeps_only_reading_notes_and_preserves_local_edits(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            project = root / "麦琪的花园项目"
            project.mkdir()
            url = "https://example/docx/abc"

            def fake_export(_cli, _url, _kind, _fmt, temporary):
                output = temporary / "export.md"
                output.write_text("<title>Test</title>\n# Test\n![图](https://feishu.cn/file/Image123)\nbody",
                                  encoding="utf-8")
                return output

            def fake_download(_cli, _token, _media_type, temporary):
                output = temporary / "media-Image123.png"
                output.write_bytes(b"image")
                return output

            with patch.multiple(sync_feishu, ROOT=root, PROJECT=project), \
                 patch.multiple(organize_feishu, PROJECT=project,
                                VIEW_MANIFEST=project / ".reading-view-manifest.json"), \
                 patch.object(sync_feishu, "source_info", return_value=(url, "docx", "Test", "1")), \
                 patch.object(sync_feishu, "export", side_effect=fake_export), \
                 patch.object(sync_feishu, "download_media", side_effect=fake_download):
                self.assertEqual(sync_feishu.sync("fake-cli", [{"title": "Test"}]), 0)
                note = project / "待分类" / "Test.md"
                self.assertIn("../_assets/", note.read_text(encoding="utf-8"))
                self.assertNotIn("飞书原件", note.read_text(encoding="utf-8"))
                self.assertNotIn(url, note.read_text(encoding="utf-8"))
                self.assertTrue((project / "_assets" / sync_feishu.filename("Test", url, "md").split("--")[1][:12]
                                 / "media-Image123.png").exists())
                self.assertFalse(list(project.rglob("*.docx")))
                self.assertFalse(list(project.rglob("*.xlsx")))
                self.assertFalse(list(root.glob(".lark-sync-tmp-*")))

                note.write_text("my local edit", encoding="utf-8")
                self.assertEqual(sync_feishu.sync("fake-cli", [{"title": "Test"}]), 0)
                self.assertEqual(note.read_text(encoding="utf-8"), "my local edit")

    def test_sheet_import_has_no_local_workbook(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            project = root / "麦琪的花园项目"
            project.mkdir()

            def fake_export(_cli, _url, _kind, _fmt, temporary):
                output = temporary / "export.xlsx"
                with ZipFile(output, "w") as archive:
                    archive.writestr("xl/workbook.xml",
                        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                        '<sheets><sheet name="Data" sheetId="1" r:id="rId1"/></sheets></workbook>')
                    archive.writestr("xl/_rels/workbook.xml.rels",
                        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                        '<Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>')
                    archive.writestr("xl/worksheets/sheet1.xml",
                        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                        '<sheetData><row r="1"><c r="A1" t="inlineStr"><is><t>Hello</t></is></c></row>'
                        '</sheetData></worksheet>')
                return output

            with patch.multiple(sync_feishu, ROOT=root, PROJECT=project), \
                 patch.multiple(organize_feishu, PROJECT=project,
                                VIEW_MANIFEST=project / ".reading-view-manifest.json"), \
                 patch.object(sync_feishu, "source_info", return_value=("https://example/sheets/abc", "sheet", "Test", "1")), \
                 patch.object(sync_feishu, "export", side_effect=fake_export):
                self.assertEqual(sync_feishu.sync("fake-cli", [{"title": "Test"}]), 0)
            self.assertIn("Hello", (project / "待分类" / "Test.md").read_text(encoding="utf-8"))
            self.assertFalse(list(project.rglob("*.xlsx")))

    def test_failed_export_does_not_change_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            project = root / "麦琪的花园项目"
            project.mkdir()
            with patch.multiple(sync_feishu, ROOT=root, PROJECT=project), \
                 patch.object(sync_feishu, "source_info", return_value=("https://example/docx/abc", "docx", "Test", "1")), \
                 patch.object(sync_feishu, "export", side_effect=RuntimeError("offline")):
                self.assertEqual(sync_feishu.sync("fake-cli", [{"title": "Test"}]), 1)
            self.assertFalse(list(project.iterdir()))


if __name__ == "__main__":
    unittest.main()
