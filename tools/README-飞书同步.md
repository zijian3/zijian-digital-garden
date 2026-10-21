# 飞书单向同步

在仓库根目录运行：

```powershell
python tools/sync_feishu.py --dry-run
python tools/sync_feishu.py --limit 1
python tools/sync_feishu.py
```

需要已安装并授权用户身份的 `lark-cli`。脚本用飞书的“原始创建者是我”筛选，逐页查完后导出到仓库根目录的 `麦琪的花园项目/`。新版文档保留 Obsidian 可读的 Markdown 和 Word 原件，Markdown 图片和画板缩略图保存在 `_assets/`；表格保留 XLSX 原件，同时在 `_表格预览/` 生成可搜索的 Markdown 单元格预览。预览保留工作表名称和单元格坐标；图片、公式与格式仍以 XLSX 原件为准。旧版文档、多维表格、幻灯片分别导出为 Word、`.base`、PowerPoint。思维笔记目前没有原样导出接口，遇到时会报告失败。

重复运行会跳过未更新的文档；发现本地文件被修改或目标路径已占用时，会保留本地文件，并把飞书版本同步到 `_incoming/`。若 `_incoming/` 内文件也被手动修改，则报告冲突。不会删除飞书文档，也不会因飞书端删除而删除本地备份。输出目录会被 Git 跟踪；本库的 Obsidian Git 插件开启了每 10 分钟自动提交与推送，所以导出的飞书资料会进入 GitHub。

飞书导出不设定时任务。需要重新抓取飞书内容时，手动运行 `python tools/sync_feishu.py`；本地文件上传 GitHub 由现有的 Obsidian Git 插件负责。

已有表格可单独重建或核对预览：`python tools/render_feishu_spreadsheets.py`、`python tools/render_feishu_spreadsheets.py --check`。在 Obsidian 中从 `_表格预览/索引.md` 查找全部表格。
