# 飞书单向同步

在仓库根目录运行：

```powershell
python tools/sync_feishu.py --dry-run
python tools/sync_feishu.py --limit 1
python tools/sync_feishu.py
```

需要已安装并授权用户身份的 `lark-cli`。脚本用飞书的“原始创建者是我”筛选，逐页查完后导出到仓库根目录的 `麦琪的花园项目/`。新版文档保留 Obsidian 可读的 Markdown 和 Word 原件；旧版文档、表格、多维表格、幻灯片分别导出为 Word、Excel、`.base`、PowerPoint。思维笔记目前没有原样导出接口，遇到时会报告失败。飞书文档中的部分嵌入资源可能仍需单独核对。

重复运行会跳过未更新的文档；发现本地文件被修改或目标路径已占用时会跳过该文档。不会删除飞书文档，也不会因飞书端删除而删除本地备份。输出目录会被 Git 跟踪；本库的 Obsidian Git 插件开启了每 10 分钟自动提交与推送，所以导出的飞书资料会进入 GitHub。脚本尚未安装定时任务；先完成一次真实导出核验，再安排周期运行。
