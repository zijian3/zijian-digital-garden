# Langfuse 提示词（中文）

这里收录 [Magis_garden_dev 的中文主提示词](https://langfuse.autogame.ai/project/cmf69yqt80007ld065hk1w65d/prompts?pageIndex=0&pageSize=50)，用于核对外部配置，不代表对应功能已经实现或验证。各提示词的版本和类型统一记录在下方目录中，不在每篇正文重复展示。

## 收录范围

- 来源目录登记 42 条中文主提示词：40 条 `chat`，2 条 `text`。当前保留 41 条可读正文（39 条 `chat`、2 条 `text`），另有 1 条损坏导出缺口。
- 只收录名称不以 `_EN`、`_JA`、`_ES` 结尾的主版本；英语、日语和西班牙语本地化版本未收录。
- 每条保存 2026-11-11 抓取时的 Langfuse `latest` 版本、角色顺序、变量占位符、Markdown 和代码块原文。
- 本目录不合并同类提示词，也不判断提示词是否仍被运行时调用；需要确认使用状态时应回到代码、配置或 Langfuse 观察记录。

## 提示词目录

| 中文用途 | Langfuse 名称 | 版本 | 类型 | 最新版本创建时间 |
|---|---|---:|---|---|
| [[道具-名称描述与视觉提示词生成]] | `ITEM_NAMING_PROMPT` | v13 | chat | 2026/11/11 14:03:13 |
| [[角色-完整设定与外观生成]] | `CHARACTER_DESCRIPTION_GENERATION` | v57 | chat | 2026/11/11 13:54:05 |
| [[任务-互动形式知识库]] | `TASK_INTERAC_KNOWLEDGE_BASE` | v3 | text | 2026/11/3 19:03:38 |
| [[角色对话-群聊回复生成]] | `NPC_GROUP_CHAT_PROMPT` | v41 | chat | 2026/11/2 19:06:30 |
| [[任务-角色专属任务大纲生成]] | `GEN_OUTLINE_V2_PROMPT` | v37 | chat | 2026/11/2 19:03:52 |
| [[角色对话-沉浸式对话与行为调度]] | `NPC_TALK_ASSISTANT_PROMPT` | v30 | chat | 2026/10/31 23:56:29 |
| [[任务-大纲转可执行任务数据]] | `QUEST2_GEN_PROMPT` | v39 | chat | 2026/10/31 13:31:23 |
| [[关卡-放置物资产筛选]] | `LEVEL_ASSET_SELECTION_PROMPT` | v15 | chat | 2026/10/30 20:36:53 |
| [[道具-强度等级判定]] | `ITEM_TIER_DETECTION` | v13 | chat | 2026/10/30 20:36:52 |
| [[道具-属性关键词设计]] | `ITEM_KEYWORD_EXTRACTION` | v17 | chat | 2026/10/30 20:36:51 |
| 道具类型判定（原导出损坏） | `ITEM_TYPE_DETECTION` | v16 | chat | 2026/10/30 20:36:51 |
| [[角色-职业选择]] | `PROFESSION_SELECTION` | v19 | chat | 2026/10/30 02:46:51 |
| [[角色记忆-群聊记忆价值评估]] | `NPC_EVALUATE_GROUP_CHAT_VALUE` | v12 | chat | 2026/10/30 02:46:51 |
| [[角色记忆-群聊内容总结]] | `NPC_SUMMARY_GROUP_CHAT_PROMPT` | v12 | chat | 2026/10/30 02:46:51 |
| [[角色对话-结构化对话与行为生成]] | `NPC_TALK_PROMPT` | v29 | chat | 2026/10/30 02:46:51 |
| [[玩家档案-从角色对话更新画像]] | `NPC_TALK_UPDATE_PROFILE_PROMPT` | v13 | chat | 2026/10/30 02:46:51 |
| [[角色-礼物偏好选择]] | `GIFT_PREFERENCE_SELECTION` | v12 | chat | 2026/10/29 21:15:50 |
| [[角色对话-收礼反应生成]] | `NPC_GIFT_PROMPT` | v6 | chat | 2026/10/29 21:15:50 |
| [[角色记忆-任务阶段记忆总结]] | `NPC_SUMMARY_STAGE_MEMORY_PROMPT` | v8 | chat | 2026/10/29 17:19:03 |
| [[角色-战斗专精选择]] | `SPECIALIZATION_SELECTION` | v15 | chat | 2026/10/29 00:37:47 |
| [[任务-任务数据纠错]] | `QUEST_CORRECTION_PROMPT` | v19 | chat | 2026/10/23 12:04:52 |
| [[角色对话-游戏知识问答回复]] | `NPC_KNOWLEDGE_REPLY_PROMPT` | v12 | chat | 2026/10/23 10:38:49 |
| [[角色对话-广场喊话回复]] | `NPC_SQUARE_CALL_PROMPT` | v21 | chat | 2026/10/21 18:39:08 |
| [[角色-立绘标注与身份推断]] | `IMAGE_UNDERSTANDING` | v33 | chat | 2026/10/15 18:56:58 |
| [[角色对话-伙伴剧情台词重写]] | `NPC_DIALOGUE_REWRITE_PROMPT` | v18 | chat | 2026/10/13 11:18:27 |
| [[任务-大纲戏剧冲突评分]] | `QUEST_OUTLINE_QUALITY_SCORE_PROMPT` | v8 | chat | 2026/9/17 16:57:54 |
| [[角色-立绘英文提示词生成]] | `CHARACTER_IMAGERY_GENERATION` | v8 | chat | 2026/9/17 16:57:54 |
| [[工具-输出语言校验]] | `TOOL_VALIDATE_OUTPUT_LANGUAGE` | v6 | chat | 2026/9/11 13:18:50 |
| [[工具-文本翻译]] | `TOOL_TRANSLATION` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色记忆-短期对话记忆总结]] | `NPC_SUMMARY_SHORT_MEMORY_PROMPT` | v9 | chat | 2026/9/11 13:18:50 |
| [[角色记忆-任务日志记忆总结]] | `NPC_SUMMARY_QUEST_MEMORY_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色记忆-长期记忆提炼]] | `NPC_SUMMARY_LONG_MEMORY_PROMPT` | v7 | chat | 2026/9/11 13:18:50 |
| [[角色行为-次日日程规划]] | `NPC_PLANNING_PROMPT` | v10 | chat | 2026/9/11 13:18:50 |
| [[角色记忆-旧版经历反思]] | `NPC_OLD_REFLECT_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色记忆-旧版观察转记忆]] | `NPC_OLD_MEMORIZE_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色行为-旧版意图规划]] | `NPC_OLD_INTENTION_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色对话-知识库查询意图识别]] | `NPC_KNOWLEDGE_INTENT_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色对话-主动搭话生成]] | `NPC_CALL_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色对话-环境话题气泡生成]] | `NPC_BUBBLE_PROMPT` | v6 | chat | 2026/9/11 13:18:50 |
| [[角色-描述转视觉标签]] | `CHARACTER_DESCRIPTION_TRANSLATION` | v15 | chat | 2026/9/11 13:18:49 |
| [[世界观-奥兹大陆设定]] | `WORLD_SETTING` | v5 | chat | 2026/2/3 14:21:50 |
| [[角色-通用角色描述资料]] | `CHARACTER_GENERAL_DESCRIPTION` | v2 | text | 2025/10/29 08:23:45 |

## 缺失的导出

`ITEM_TYPE_DETECTION` v16 的原导出正文几乎全部为问号，已退出使用。目录保留来源名称、版本与创建时间；需要使用时从 Langfuse 取回对应版本，不按其他类型表猜填原提示词。此处缺失指本地导出，不代表线上功能未实现。
