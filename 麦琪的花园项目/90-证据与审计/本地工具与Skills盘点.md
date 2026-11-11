# 《麦琪的花园》本地工具与 Skills 盘点

盘点日期：2026-10-21。来源为 `C:\GenerativeGame\GenerativeGame` 当前本地文件、各工具入口/README，以及作者 `wangweichao <wangweichao@autogame.ai>` 在当前全部 Git 引用中的提交。这里的“主线普通提交数”表示该作者的非合并、非快照提交触及对应路径的次数；一次提交可以触及多个工具，也不能仅凭路径认定整个工具由一人从零开发。当前未提交文件只作为本地能力记录，不算已提交成果。

## 核心判断

你的工具工作不止是写辅助脚本，而是在搭建一条内容生产链：**DataTable 与场景源数据 -> 可视化编辑/批量计算 -> 校验和回导 -> Unreal 资产 -> 百科与资源诊断**。Git 主线证据最强的是场景编辑、掉落与经济分析、合成和装备数值编辑、资源 Wiki，以及武器帧 Pivot 处理。当前本地还保留了更完整的回导、战斗审计、自动化与 Skills 工作流，其中一部分只有暂存快照或未提交状态，不应当作已经进入主线的交付。

## 有主线提交的工具

| 工具/路径 | 你具体在做什么 | 主线普通提交数 | 代表证据 |
| --- | --- | ---: | --- |
| `Plugins/SceneMapEditor` + `Tool/SceneMapEditor` | 扩展 UE 场景编辑器的蓝图实例参数、保存/旧场景兼容、地皮与重叠诊断、随机放置物、场景筛选和 JSON 导出；大量 `.smap` 场景文档也由此维护。插件路径 14 次，场景文档路径 58 次，两者有重叠，不能相加为独立功能数。 | 14 / 58 | `742d1ba7ba`、`75705216fa`、`504377989c` |
| `Tool/DropAnalyzer` | 建立掉落池、掉落数据、物品来源和期望价值的检查/编辑界面；继续加入生活技能掉落、采集等级和配置同步检查。报表是配置分析，不等于实测玩家收益。 | 38 | `7c4a5c3428`、`a130cbb695`、`044c07e9d7` |
| `Tool/ItemValueCalculator` | 开发道具/装备属性分配界面，维护类别与阶级系数，支持保存道具、按分配比例重算、校验和旧数据修复，并生成表格配置。 | 27 | `43a170767b`、`25dc7c49ee` |
| `Tool/CompositeEditor` | 为 `DT_Composites` 建立工作台、配方列表和配方编辑三栏界面；后续增加图纸标记及“是否已有图纸”筛选，便于查找和维护配方。 | 13 | `2f556aebfd`、`c91cb2de44`、`504377989c` |
| `Tool/PriceCalculator` | 根据基础价格、配方和工作台溢价推导成本，提供 GUI、缺失/循环依赖检查、增量更新和商品价格维护；与 `DT_ItemPrice` 和成本快照衔接。 | 9 | `bf712765ef`、`044c07e9d7` |
| `Tool/ResourceFlowGraph` | 从道具、配方、掉落、怪物、生态事件和场景 JSON 建立真实资源关系；从图谱工具发展成可搜索、分类浏览、查看条目和诊断的项目 Wiki，后续加入事件点权重推演。 | 8 | `d364849093`、`e4cbb8a76a`、`ecd9be3a71` |
| `Plugins/WeaponFramePivotFixer` | 给武器 Sprite 方向帧批量设置 Pivot，扩展链锯、镐/Mining 等处理模式，减少武器动作逐帧手调。 | 5 | `457ac7b599`、`6c591eb15f`、`b5e06848d2` |
| `Tool/MonsterDataTool` | 维护怪物设计数据、模型计算表和报告，并随怪物/区域内容迭代配置。该目录的提交主要是数据和报告更新。 | 3 | `d922b363a3`、`d24dc95e4b` |

另有图标导出与补全脚本，如 `Tool/export_icon_list_textures.py`、`Tool/Run-ExportIconListTextures.ps1`，以及 `Tool/ExportedIconMissingTextures` 的大量图片变动。它们服务于道具 Icon 补齐和 Wiki 展示；大量图片文件变动不等于同数量的独立工具功能。

## 当前本地能力

这些目录在本地能看到具体代码或说明，但在这批作者提交中没有对应的主线普通提交，或只出现在其他引用的快照。它们能描述当前工作环境和正在形成的工作流，不能直接写成“已由你提交上线”。

| 本地目录 | 当前内容 | 与本次个人 Git 记录的关系 |
| --- | --- | --- |
| `Tool/EditorAutomation/DataTableImport` | 从 `Tool/Table` JSON 回导 UE DataTable，支持 dry-run、源路径保护、缺失表创建、CompositeDataTable 刷新及第二进程读回校验。 | 作者路径变动仅见其他引用快照；当前还有未提交修改。 |
| `Tool/EditorAutomation/AnimSequenceExport` | 从技能源表和 PaperZD 资产导出结构化战斗动画序列数据，记录输入指纹并做合并校验。 | 作者路径变动仅见其他引用快照；当前还有未提交修改。 |
| `Tool/CombatBalance`、`Tool/EquipmentAudit` | 静态数值/词条/规则审计、阶段配装与裂隙奖励检查，以及 UE/PIE 运行探针。工具文档明确区分配置检查和实机验证。 | 当前本地存在；这 900 条作者提交未提供主线工具代码归属证据。 |
| `Tool/EquipmentAffixTest` | 脱离 UE 抽样词条组合，检查权重、互斥与配置规则，另有战斗规则回归脚本。 | 作者路径变动仅见其他引用快照。 |
| `Tool/NPCComfortTool`、`Tool/PlaceableHealthTool` | 分别提供 NPC 舒适度建议/配置，以及放置物血量归一化的预览、应用与验证流程。 | 当前本地工具；本次作者主线提交没有覆盖对应目录。 |
| `Tool/SchedulePlanner` | NPC 日程可视化配置器，连接地图、时间线、NPC 名册、策略和写回校验。 | 当前本地工具；本次作者主线提交没有覆盖对应目录。 |
| `Tool/CharacterCreation` | 已转为固定 NPC 生成链路的离线诊断、CDN 图片下载与 `2x4` 到 `1x8` 的重排工具。 | 当前本地工具；本次作者主线提交没有覆盖对应目录。 |
| `Tool/Balance`、`Tool/Neo4J_Converter_tool` | 前者拆分经济价值、装备评分和商店价格的策略数据；后者把 UE DataTable 转为 Neo4j 图谱。 | 作者触及记录只在其他引用快照，不能据此认定主线交付。 |

`Tool/EditorAutomation/WeaponSkill`、`ShieldWeaponAnimation`、`BoomerangProjectile`、`MissileIdMigration` 等本地目录还保存了具体武器/投射物的批量处理和验证脚本。这些更接近特定问题的自动化，不宜与已经有主线提交的通用编辑器混为一项。

## Skills 与规则

项目 Skills 的价值是把常见工作从“记得怎么做”变成可重复的步骤、事实来源和验证门槛。当前有 **7 个 `.agents/skills` 入口**，另有 **104 个 Cursor Skill 文件**；后者包含项目专用和大量插件/第三方文档，不能把 104 个都当作你的个人创作。

| Skill/规则 | 解决的问题 | 提交与本地状态 |
| --- | --- | --- |
| `.agents/skills/generativegame-item-config` | 统一物品、放置物和地皮配置：先确认物品身份与引用，再补外观、描述、`DescForLLM`、校验和回导。 | `c91cb2de44` 进入主线；当前文件另有未提交修改。 |
| `.agents/skills/item-desc-for-llm` | 规定 `DT_Items.DescForLLM` 如何引用真实玩法事实，服务 NPC 记忆、对话、检索与生成系统。 | `c91cb2de44` 进入主线；当前文件另有未提交修改。 |
| `.agents/skills/monster-animal-description` | 限定怪物/动物描述字段和事实核对范围，避免文案改写顺手改动掉落或平衡配置。 | `c91cb2de44` 进入主线。 |
| `.cursor/skills/combat-rule-config` | 从战斗意图拆解 Behavior、Judge、Result、Buff 和 Projectile 引用，验证完整规则后回导。 | `2222708533` 进入主线。 |
| `.cursor/skills/WeaponFramePivotFixer` | 沉淀武器方向帧 Pivot 修复器的命名、模式与批处理使用规则。 | 3 条作者主线提交触及此 Skill。 |
| `.cursor/skills/GenerativeGame` 与 `Docs/skills/item-config` | 历史项目工作流，覆盖物品、任务、NPC 日程/偏好和工具入口；物品配置资料有单独上传与补传。 | 分别有 7 条和 2 条作者主线普通提交触及对应路径。 |
| `.agents/skills/ue-datatable-import` | 把 JSON 修改与 `.uasset` 回导、dry-run、源保护、独立读回串起来。 | 当前文件有未提交修改；作者路径变动只见其他引用快照。 |
| `.agents/skills/topdown-world-level-design`、`equipment-combat-rule-copy` | 分别约束区域 POI/场景审计，以及装备战斗文案只改展示字段。 | 当前本地未跟踪目录；作者记录只见其他引用快照。 |
| `.agents/skills/game-economy-balance` | 统一价格、掉落、生产、战斗属性等数值口径，要求区分配置、推导值与已验证运行结果。 | 项目中已跟踪，但这批作者提交没有触及该文件。 |

`AGENTS.md`、`.claude/CLAUDE.md`、`.cursor/rules` 与 `Docs/agent_rules_index.md` 组成多 Agent 入口；项目文档和源码是共享事实源。你参与维护过部分 Cursor/项目 Skill 内容，但不能把项目随附的所有插件 Skill 都归入个人成果。

## 用于个人复盘

> 我围绕游戏内容生产建立并维护了场景、合成、掉落、价格与装备数值等内部工具，开发资源关系图谱和项目 Wiki，帮助策划从配置、检查到资源定位形成更短的迭代链路；同时把物品配置、描述、战斗规则与 DataTable 回导等重复工作沉淀为项目 Skills 和校验流程。

这段话以有主线提交的工具和 Skill 为主体。谈当前本地尚未提交的自动化、审计器或新 Skill 时，适合补一句“正在完善”，并在正式对外材料中再核对团队分工、使用范围和实际效果。
