---
内容类型: 外部资料与助手分析
理解状态: 待确认
---

# AI 导航

NPC 卡在门口，可能是目标、路径、局部避障或动作执行的问题。先分清这一条链，再决定应该修改空间、导航数据还是行为。

## 把目的地、规划与移动分开

Reynolds 用 action selection、steering 与 locomotion 区分目标选择、局部移动控制和身体动作，并特别讨论 pathfinding 与 steering 的区别。

路径规划类似先得到一份路线指示；沿路行走时，还需要转向、避开障碍与其他角色、减速并停在目标附近。具体身体再把控制信号转成速度、姿态与动画。

因此，大体型怪物可能有路径，却过不了转角或门扇区域；同伴知道出口，也可能互相阻挡；敌人抵达附近，却因没有合适减速或转向空间而冲过目标。动态门和可破坏墙还会改变原本有效的通行条件。

局部行为也有优先级。例如发生碰撞威胁时，避障可以优先于追逐，威胁解除后再继续前进。Reynolds 的经典拆分提供了理解问题的层次，具体实现仍需结合现代移动与动画系统。

## 根据项目条件选择搜索表示

Sturtevant 用同一空间比较 grid、waypoint graph 和 navmesh。选择时需要一起考虑内存、世界位置的定位、规划、平滑与跟随、动态修改，以及实现和调试成本。

| 表示 | 可以利用的特点 | 需要承担的代价 |
| --- | --- | --- |
| Grid | 简单、直接，地形成本与通行状态易更新 | 大世界内存与搜索成本可能较高，路线常需平滑 |
| Waypoint graph | 稀疏，存储与搜索便宜，已知连接易开关 | 可能需要手工布点，离图定位、未知破坏与平滑碰撞较难 |
| Navmesh | 用多边形表达可行走空间，规划和平滑较自由 | 特殊几何、动态修改与工具实现更复杂，小项目可能投入过大 |

这里比较的是服务玩法的总成本。更复杂的表示，需要有当前问题值得付出这些成本的理由；该章节是架构比较，不能直接替代生产级实现教程。

## 生成导航数据之后，还需要运行时系统

Recast 的模块划分提供了一个具体例子：`Recast` 生成 navmesh，`Detour` 负责查询与寻路，`DetourTileCache` 处理分块与重烘焙，`DetourCrowd` 处理移动和群体避障，`DebugUtils` 显示调试数据。

生成成功，只能确认某部分数据存在。门的状态、不同体型、运行时路径与局部移动仍需连通；具体性能和重烘焙成本，也需要在实际引擎中测量。

## 导航调试

下面是助手据材料整理的排查顺序。沿链找到最先失去正确结果的一处，再缩小修改范围：

```text
当前目标是否正确
→ 世界位置是否定位到有效搜索空间
→ 路径是否存在，并反映当前门与障碍状态
→ 平滑后的路径是否仍然可走
→ 局部移动是否能避开障碍与其他角色
→ 当前体型、速度和动画是否真的执行得了
```

调试画面可以显示目标、路径、连接开关、局部转向与避障、卡住时间和门状态。它们帮助区分“算得出”与“走得到”。原书 Navigation 页仍是提纲，本篇的主要导航知识来自文末外部资料。

## 资料与延伸

> [!info]- 来源与说明
> 来源状态沿用原笔记的核对记录。
>
> - [(stub) Navigation](https://book.leveldesignbook.com/process/scripting/nav) 只有约 800 字节，明确自称 “very unfinished”。它只列出 steering、pathfinding、A*、node graph、navmesh、避障、编队和调试工具等标题。因此，本文的导航知识主要来自下列外部来源，不能记成原书已经讲过。
>
> - Craig W. Reynolds，[Steering Behaviors For Autonomous Characters](https://www.red3d.com/cwr/steer/gdc99/)，GDC 1999，作者当时任职 Sony Computer Entertainment America。本文核对了官方论文网页；它区分 action selection、steering 和 locomotion，并讨论 seek / flee、arrival、pursuit / evasion、obstacle avoidance、path following、collision avoidance、flocking、leader following 及行为组合。
> - Nathan R. Sturtevant，[Choosing a Search Space Representation](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter18_Choosing_a_Search_Space_Representation.pdf)，《Game AI Pro》，2013，第 18 章，pp. 253-258。已核对完整六页正文与图 18.1；章节比较 grid、waypoint graph 和 navigation mesh。
> - Recast Navigation，[官方仓库与 README](https://github.com/recastnavigation/recastnavigation)。用于核对成熟导航工具链怎样拆分生成、运行时查询、流式更新、群体移动和调试可视化，不用来证明所有项目都应选择 Recast。

> [!note]- 相关笔记
> - 补充 [[04-游戏设计/10-方法论/空间与引导/空间结构|空间结构设计]]：布局中的连接不是永远存在的线，而是随任务、门和遭遇状态变化的承诺。
> - 支持 [[04-游戏设计/00-未内化/战斗与AI/战斗与遭遇|战斗空间是关系设计]]：敌人角色和技能必须经过导航、体型、门宽、标记与动态障碍才能在空间中兑现。
> - 补充 [[04-游戏设计/00-未内化/战斗与AI/怪物行为|玩家看见的智能]]：玩家看到的“聪明”不仅来自决策，还来自目标选择、路径、steering、locomotion 和状态反馈没有互相打架。
> - 连接 [[04-游戏设计/00-未内化/空间与引导/寻路设计|引导不是操控]]：门的可用状态必须被玩家理解；永久布景门、暂时锁门和可解锁门若共用一种表达，会制造错误承诺。
> - 支持 [[04-游戏设计/10-方法论/制作与协作/关卡制作流程#测试与评审|测试不是验收]]：脚本测试要覆盖正常流程以外的重复进入、逆行、中断、死亡、读档、多人分离和 NPC 卡住。
