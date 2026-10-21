# 飞书单向同步

在仓库根目录运行：

```powershell
python tools/sync_feishu.py --dry-run
python tools/sync_feishu.py --limit 1
python tools/sync_feishu.py
```

需要已安装并授权用户身份的 `lark-cli`。脚本用飞书的“原始创建者是我”筛选，逐页查完后导出到 `麦琪的花园项目/原始导出/`。DOCX、XLSX、Base、附件和逐格预览都保留在这里，文件名中的哈希仅用于识别源文件。项目根目录另生成按主题分类、文件名不带哈希的 Markdown 阅读版；表格阅读版按工作表和原始行序呈现，不显示单元格坐标。公式、图片位置和格式仍以 XLSX 原件为准。思维笔记目前没有原样导出接口，遇到时会报告失败。

重复运行会跳过未更新的文档；发现原始导出被修改或目标路径已占用时，会保留本地文件，并把飞书版本同步到 `原始导出/_incoming/`。若 `_incoming/` 内文件也被手动修改，则报告冲突。不会删除飞书文档，也不会因飞书端删除而删除本地备份。阅读版由 `tools/organize_feishu.py` 维护；若阅读版被手动修改，生成器会保留本地修改并报告。输出目录会被 Git 跟踪；本库的 Obsidian Git 插件负责本地文件的自动提交与推送。

飞书导出不设定时任务。需要重新抓取飞书内容时，手动运行 `python tools/sync_feishu.py`；本地文件上传 GitHub 由现有的 Obsidian Git 插件负责。

已有表格可单独重建或核对逐格预览：`python tools/render_feishu_spreadsheets.py`、`python tools/render_feishu_spreadsheets.py --check`。阅读版可单独刷新：`python tools/organize_feishu.py`。在 Obsidian 中从 `麦琪的花园项目/README.md` 按主题阅读；原始逐格预览见 `麦琪的花园项目/原始导出/_表格预览/索引.md`。
