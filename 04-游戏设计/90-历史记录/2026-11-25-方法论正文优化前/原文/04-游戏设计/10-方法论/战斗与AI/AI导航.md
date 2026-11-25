---
内容类型: 外部资料与助手分析
理解状态: 待确认
---

# AI 导航

角色决定去哪里、怎样找到路线、怎样沿路移动，属于不同层次。调试时沿这条链定位问题。

## 终点、路线与移动

### 1. Reynolds 的三层拆分

Reynolds 把自主角色运动拆成：

```text
Action selection：决定现在追求什么目标
-> Steering：在局部环境中朝目标移动并实时修正
-> Locomotion：身体怎样把控制信号变成实际动作
```

他还明确区分 pathfinding 与 steering：A* 或 Dijkstra 在图上求出一条路线，类似“书面行车指示”；steering 则像真实驾驶，沿路线前进时还要转向、避障、减速和应对其他移动者。

这对关卡设计很重要，因为“能算出路径”不等于“能走得像一个角色”：

- 大体型怪物可能有路径，却过不了转角或门扇扫过区域。
- 同伴可能知道出口，却在门口互相阻挡。
- 敌人可能沿最短路到达，却因没有 arrival 或转向空间而冲过目标。
- 预烘焙路线可能有效，但动态门、可破坏墙和其他角色会在局部改变可行移动。

Reynolds 还说明行为可以混合或按优先级处理。例如潜在碰撞出现时，obstacle avoidance 可以高于追逐；没有碰撞威胁时才继续使用低优先级目标。这不是特定游戏的现成参数，而是理解“为什么 NPC 有目标却仍会撞门”的分层工具。

### 2. 搜索空间表示是项目取舍，不是技术进化榜

Sturtevant 的图 18.1 用同一空间展示原图、grid、waypoint graph 和 navmesh。比较标准包括：

- 构建与存储的内存成本。
- 从世界坐标定位到搜索表示的成本。
- 路径规划成本。
- 路径平滑和跟随的质量与成本。
- 运行时动态修改的成本。
- 实现、工具、测试和调试时间。

三种表示各有条件：

| 表示 | 主要优势 | 主要代价与风险 |
| --- | --- | --- |
| Grid | 简单、易编辑、定位直接、地形成本和通行状态易动态更新 | 大世界内存和搜索成本高；网格路径常需平滑 |
| Waypoint graph | 稀疏、存储和搜索便宜；已知变化如门关闭时容易禁用连接 | 节点常需手工布置；角色离开图后难定位；未知的几何破坏难更新；平滑后可能碰撞 |
| Navmesh | 多边形较准确表达可行走空间；表示粗、规划快、平滑自由度高 | 实现和特殊几何处理更难；动态修改可能昂贵；小项目可能过度建设 |

章节最终判断是：最好的是在服务玩法的同时让开发成本最小的表示。它没有把 navmesh 宣布为自动正确答案。

### 3. Recast 展示的是一条工具链

Recast 官方仓库把导航拆成多个模块：

- `Recast` 从关卡几何体素化并生成 navmesh。
- `Detour` 负责运行时加载、查询和寻路。
- `DetourTileCache` 支持分块、流式数据和重烘焙。
- `DetourCrowd` 处理角色移动、碰撞规避和群体模拟。
- `DebugUtils` 绘制导航数据与行为。

这再次说明导航不是一个“烘焙按钮”。生成成功只证明有数据；还需要运行时查询、动态状态、局部移动、不同体型代理和调试证据。Recast 是成熟实现的例子，不是当前项目必须采用的方案。

## 导航调试

以下为助手据资料整理的调试思路。

```text
目标选择正确吗？
-> 世界位置能定位到搜索空间吗？
-> 路径存在且反映当前门/障碍状态吗？
-> 路径平滑后仍在可行走区域吗？
-> steering 能避开局部障碍和其他角色吗？
-> locomotion 能以该体型、速度和动画真正执行吗？
```

只显示绿色 navmesh 不足以证明 NPC 可用。调试画面至少应能显示当前目标、规划路径、路径连接状态、局部转向/避障、卡住时间和门的状态变化。

## 适用边界

- Navigation 原页仍是 stub。本文补上了基础导航概念，却没有替原书完成 A*、层级寻路、动态障碍、off-mesh links、不同代理尺寸或网络同步教程。
- Reynolds 的论文发表于 1999 年，提供的是稳定的概念拆分和经典 steering 行为，不代表现代群体避障、动画驱动移动或复杂地形的最终实现。
- 《Game AI Pro》第 18 章是六页的架构比较，适合建立取舍维度，不足以据此实现生产级导航系统。
- Recast README 描述工具模块和生成流程，不是独立性能证据；具体引擎集成、参数与动态重烘焙成本仍需在项目中测量。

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
> - 支持 [[04-游戏设计/10-方法论/战斗与AI/战斗与遭遇|战斗空间是关系设计]]：敌人角色和技能必须经过导航、体型、门宽、标记与动态障碍才能在空间中兑现。
> - 补充 [[04-游戏设计/10-方法论/战斗与AI/怪物行为|玩家看见的智能]]：玩家看到的“聪明”不仅来自决策，还来自目标选择、路径、steering、locomotion 和状态反馈没有互相打架。
> - 连接 [[04-游戏设计/10-方法论/空间与引导/寻路设计|引导不是操控]]：门的可用状态必须被玩家理解；永久布景门、暂时锁门和可解锁门若共用一种表达，会制造错误承诺。
> - 支持 [[04-游戏设计/10-方法论/制作与协作/关卡制作流程#测试与评审|测试不是验收]]：脚本测试要覆盖正常流程以外的重复进入、逆行、中断、死亡、读档、多人分离和 NPC 卡住。
