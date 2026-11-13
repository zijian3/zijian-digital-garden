---
type: bilingual-translation
book_id: level-design-book-study
translation_source: AI 初译或助手校译，社区译文仅作对照
---

# What is level design：中文译文

<!-- id: ldb-introduction-0001 -->

# 什么是关卡设计

^ldb-introduction-0001

<!-- id: ldb-introduction-0002 -->

什么是关卡、什么是关卡设计，以及如何使用本书

^ldb-introduction-0002

<!-- id: ldb-introduction-0003 -->

## 什么是关卡

^ldb-introduction-0003

<!-- id: ldb-introduction-0004 -->

![[书架/01-书籍/The Level Design Book/资料/附件/3e21a7c563236ac181c3be88.jpg]]



篮球场示意图叠加在《光环1》的血腥峡谷（Blood Gulch）地图俯视图上，作者：[@neilsonks（来自 Twitter）](https://twitter.com/neilsonks/status/1658549380691968003)

^ldb-introduction-0004

<!-- id: ldb-introduction-0005 -->

**关卡**是游戏进行的空间。例如：

^ldb-introduction-0005

<!-- id: ldb-introduction-0006 -->

* 《堡垒之夜》中的岛屿、《罗布乐思》中的障碍赛道（“obby”）
* 篮球场、赛道或游乐场
* 《地产大亨》的棋盘、填字游戏、涂色书

^ldb-introduction-0006

<!-- id: ldb-introduction-0007 -->

这些游戏空间都为玩家的移动和交互设定了**边界**。

^ldb-introduction-0007

<!-- id: ldb-introduction-0008 -->

不同的关卡带来**变化**。例如，所有篮球场的形状都大致相同，但室外球场和室内体育馆会带来不同的**体验**、**文化**和**氛围**。

^ldb-introduction-0008

<!-- id: ldb-introduction-0009 -->

关卡设计师关注的是，不同的游戏空间如何影响玩家的**感受**和**行为**。

^ldb-introduction-0009

<!-- id: ldb-introduction-0010 -->

## 什么是关卡设计

^ldb-introduction-0010

<!-- id: ldb-introduction-0011 -->

我们对关卡设计采用宽泛的定义，但有一点需要特别说明：

^ldb-introduction-0011

<!-- id: ldb-introduction-0012 -->

**关卡设计是为电子游戏规划和构建空间的实践……**

^ldb-introduction-0012

<!-- id: ldb-introduction-0013 -->

**……这些游戏通常是第一人称或第三人称动作射击游戏。**

^ldb-introduction-0013

<!-- id: ldb-introduction-0014 -->

本书对横版卷轴平台游戏、俯视角策略游戏或非战斗游戏的设计仍有帮助。但无论好坏，大多数关卡设计理论都默认以 3D 射击游戏为讨论对象。这一惯例可以追溯到 20 世纪 90 年代，当时射击游戏占据主流，关卡设计师这一岗位也在那时诞生。

^ldb-introduction-0014

<!-- id: ldb-introduction-0015 -->

*想进一步了解关卡设计师这一岗位的历史，请参阅* [*关卡设计师的历史*](https://book.leveldesignbook.com/culture/history-level-designer.md)*。*

^ldb-introduction-0015

<!-- id: ldb-introduction-0016 -->

![[书架/01-书籍/The Level Design Book/资料/附件/6754182812eeae5abd118b31.jpg]]

*《神秘海域4》“登岛”（island arrival）场景的白盒开发截图，作者：Em Schatz*

^ldb-introduction-0016

<!-- id: ldb-introduction-0017 -->

### 功能性关卡设计与场景美术

^ldb-introduction-0017

<!-- id: ldb-introduction-0018 -->

关卡设计师专注于塑造玩家的行为。在大型工作室中，他们经常需要编写文档、绘制[布局图](https://book.leveldesignbook.com/process/layout.md)、搭建[白盒](https://book.leveldesignbook.com/process/blockout.md)、观察[试玩测试](https://book.leveldesignbook.com/process/blockout/playtesting.md)，并对地图和[遭遇战](https://book.leveldesignbook.com/process/combat/encounter.md)进行[平衡调整](https://book.leveldesignbook.com/process/combat/balance.md)。

^ldb-introduction-0018

<!-- id: ldb-introduction-0019 -->

相比之下，**场景美术师**更关注画面表现。他们对模型、材质、场景陈设和[光照](https://book.leveldesignbook.com/process/lighting.md)进行[美术加工](https://book.leveldesignbook.com/process/env-art.md)，以完善关卡的视觉效果。虽然这些工作大多属于装饰，但出色的场景美术能支持体验设计目标，帮助玩家更好地游玩。

^ldb-introduction-0019

<!-- id: ldb-introduction-0020 -->

因此，可以从两个角度理解关卡设计：

^ldb-introduction-0020

<!-- id: ldb-introduction-0021 -->

* 按照*行业内的正式定义*，首字母 L、D 大写的“Level Design（关卡设计）”*不包含场景美术*
* 按照*日常的广义理解*，“level design（关卡设计）”*包含场景美术*，涵盖关卡中的一切内容

^ldb-introduction-0021

<!-- id: ldb-introduction-0022 -->

出于学习需要，本书侧重于*行业正式定义*下的“Level Design（关卡设计）”，但请始终记住，玩家体验的是*日常广义理解*中的“level design（关卡设计）”这一整体。

^ldb-introduction-0022

<!-- id: ldb-introduction-0023 -->

![[书架/01-书籍/The Level Design Book/资料/附件/edc5f67eef9581f6f7cf1ad9.jpg]]

*对比“Level Design（狭义关卡设计）”“level design（广义关卡设计）”与“场景美术”的示意图，配图展示了《Dust 514》中盖伦特研究设施（Gallente Research Facility）的制作过程*

^ldb-introduction-0023

<!-- id: ldb-introduction-0024 -->

### 房间设计与世界设计

^ldb-introduction-0024

<!-- id: ldb-introduction-0025 -->

关卡设计师可能会花上几天甚至几周来设计一个房间。

^ldb-introduction-0025

<!-- id: ldb-introduction-0026 -->

但对于拥有成百上千个房间的大型大逃杀游戏、开放世界游戏或大型多人在线游戏（MMO）来说，反复推敲单个房间并不现实。**世界设计师**考虑[动线](https://book.leveldesignbook.com/process/layout/flow.md)和[寻路引导](https://book.leveldesignbook.com/process/blockout/wayfinding.md)时，着眼于街区而非房屋、生物群系而非具体地点、类别而非个例。这种着眼于共性的设计方法为玩家和系统留出了发挥空间。但如果没有玩家或系统来填充这些空白，最终的世界就可能显得空旷或单调。

^ldb-introduction-0026

<!-- id: ldb-introduction-0027 -->

要打造有明确引导或按脚本展开的体验，就要像建筑师一样，对每个房间都精雕细琢。

^ldb-introduction-0027

<!-- id: ldb-introduction-0028 -->

但对于空间广阔、玩家众多、系统丰富的游戏，世界设计则让你能像城市规划师一样，采用干预更少的设计方式。

^ldb-introduction-0028

<!-- id: ldb-introduction-0029 -->

![[书架/01-书籍/The Level Design Book/资料/附件/4dd0785c83c5e983eb40b8e0.jpg]]

*在《堡垒之夜》的“欢乐公园”中，每栋房屋内部的房间布局，不如整个街区的整体形态重要*

^ldb-introduction-0029

<!-- id: ldb-introduction-0030 -->

### 理论与“动手做图”

^ldb-introduction-0030

<!-- id: ldb-introduction-0031 -->

这是一本书，所以我们显然认为阅读有益。

^ldb-introduction-0031

<!-- id: ldb-introduction-0032 -->

但与学习其他艺术一样，书本只能引你入门。总有一个时候，你必须合上书，动手做些关卡。

^ldb-introduction-0032

<!-- id: ldb-introduction-0033 -->

如果你向《雷神之锤》社区的地图作者提一大堆问题，按照社区的传统，对方会直截了当地回答：**“动手做图。”** 这句简短的话可能显得粗鲁，但本意是鼓励你成长，就像是在说：“别再拖延了，你会弄明白的；现在就去试着做吧，你已经准备好了。”

^ldb-introduction-0033

<!-- id: ldb-introduction-0034 -->

成为关卡设计师的唯一途径……就是制作关卡。理想情况下，要做很多关卡。

^ldb-introduction-0034

<!-- id: ldb-introduction-0035 -->

*不知道该做什么？请参阅我们推荐的* [*项目列表*](https://book.leveldesignbook.com/learning/projects.md)*。*

^ldb-introduction-0035

<!-- id: ldb-introduction-0036 -->

有时我们会用“地图”代替“关卡”。“地图”意味着一个形态自由、支持多样玩法的空间，而“关卡”则意味着更多按脚本安排的引导。

^ldb-introduction-0036

<!-- id: ldb-introduction-0037 -->

不过，这不是什么大问题。这两个词可以混用。

^ldb-introduction-0037

<!-- id: ldb-introduction-0038 -->

![[书架/01-书籍/The Level Design Book/资料/附件/4b3745c9da8c8ed395bb89cb.jpg]]

*《雷神之锤 1》模组 Arcane Dimensions 的起始枢纽区截图，由 Simon "sock" O'Callaghan 等人制作*

^ldb-introduction-0038

<!-- id: ldb-introduction-0039 -->

## 理念

^ldb-introduction-0039

<!-- id: ldb-introduction-0040 -->

本书基于对关卡设计的一些特定理念和信念写成。

^ldb-introduction-0040

<!-- id: ldb-introduction-0041 -->

### 更清晰的理论

^ldb-introduction-0041

<!-- id: ldb-introduction-0042 -->

大多数关卡设计书籍要么过于学术化、概念化，要么过于商业化，将问题过度简化。我们希望解释并拓展一线关卡设计师使用的那套语言，同时保持足够的批判意识，摒弃不加推敲的思维方式。

^ldb-introduction-0042

<!-- id: ldb-introduction-0043 -->

关卡设计师往往缺乏讨论形状与体积的语言，而建筑学中的[体量设计](https://book.leveldesignbook.com/process/blockout/massing.md)概念能为他们提供很大帮助。我们引用外部领域的概念时，常常没有意识到它们更深层的渊源；例如，[关键路径](https://book.leveldesignbook.com/process/layout/flow.md#critical-path)源自关键路径法，这是工程领域用来界定范围和检查依赖关系的工具。用词和理论不够精确，会妨碍思考与沟通。

^ldb-introduction-0043

<!-- id: ldb-introduction-0044 -->

![[书架/01-书籍/The Level Design Book/资料/附件/6510edb23be7b7279cd08c35.png]]

*建筑中采用的各种自然采光策略，出自 Francis Ching 的《形式、空间和秩序》*

^ldb-introduction-0044

<!-- id: ldb-introduction-0045 -->

### 放眼全局

^ldb-introduction-0045

<!-- id: ldb-introduction-0046 -->

虽然关卡设计师应该关注玩家行为，但有时我们必须拉远视角，审视全局。

^ldb-introduction-0046

<!-- id: ldb-introduction-0047 -->

关卡融合了空间设计、艺术、心理学、编程与文化。从玩家的角度看，关卡设计与场景美术并无区别。凡是会影响游戏世界的事物，都属于关卡设计的范畴。

^ldb-introduction-0047

<!-- id: ldb-introduction-0048 -->

不要迷信那些过于简单的“该做什么、不该做什么”式规则。关卡不仅仅是房间与掩体方块的集合，也不仅仅是点缀着岩石和树木的地形。关卡拥有历史、文化和意图；作为负责任的设计师，我们必须考虑完整的游玩体验。

^ldb-introduction-0048

<!-- id: ldb-introduction-0049 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e4a7a4b4e355ee3a6765a1f2.png]]

*Steve Lee 在 GDC 2017 上的演讲《整体关卡设计方法》中的一帧画面*

^ldb-introduction-0049

<!-- id: ldb-introduction-0050 -->

### 保持活力，免费开放

^ldb-introduction-0050

<!-- id: ldb-introduction-0051 -->

纸质出版的形式往往注定了关卡设计书籍会在短短几年内过时。幸运的是，本书是一部在线书籍。在可预见的未来，我们打算随着关卡设计领域出现的新发展与趋势，持续更新本书。别死掉。

^ldb-introduction-0051

<!-- id: ldb-introduction-0052 -->

这本在线书籍会一直免费开放，直到服务器关闭——即便到了那时，其内容也很可能会在互联网各处得到存档。关卡设计是整个社区共同创造的成果，因此也应该继续由社区自由共享。**我们绝不会为本书设置付费阅读门槛，也不会出售本书的任何副本。**

^ldb-introduction-0052

<!-- id: ldb-introduction-0053 -->

本书中未署名的文字（以及未署名的图片／内容）均依据较为宽松的知识共享（Creative Commons）BY-NC-SA 4.0 许可协议[授权](https://book.leveldesignbook.com/appendix/license.md)。你不得出售本书，也不得出售其任何移植版或译本。**所有副本、译本及衍生作品都必须保持免费，并开放获取。**

^ldb-introduction-0053

<!-- id: ldb-introduction-0054 -->

![[书架/01-书籍/The Level Design Book/资料/附件/878fa90416e6fa5d6e76fc77.png]]

*所有未署名的文字和图片均采用 CC-BY-NC-SA 4.0 许可协议授权*

^ldb-introduction-0054

<!-- id: ldb-introduction-0055 -->

## 如何使用本书

^ldb-introduction-0055

<!-- id: ldb-introduction-0056 -->

本书由四个部分组成：

^ldb-introduction-0056

<!-- id: ldb-introduction-0057 -->

[**流程**](https://book.leveldesignbook.com/process/overview.md)详细介绍关卡设计的核心概念，是初学者和需要学习关卡设计工作流程与术语的学生的必读内容。大多数读者应该从这里开始。

^ldb-introduction-0057

<!-- id: ldb-introduction-0058 -->

[**文化**](https://book.leveldesignbook.com/culture/overview.md)从多个视角探讨关卡设计的趋势，并简要介绍建筑、光照及其他与关卡设计相关技艺的历史。

^ldb-introduction-0058

<!-- id: ldb-introduction-0059 -->

[**案例研究**](https://book.leveldesignbook.com/studies/overview.md)分析并拆解特定关卡的运作方式，配有示意图和截图。

^ldb-introduction-0059

<!-- id: ldb-introduction-0060 -->

[**实践项目**](https://book.leveldesignbook.com/learning/projects.md)为学生和爱好者提供自学教程与项目创意。教师请参阅[教育工作者须知](https://book.leveldesignbook.com/learning/notes.md)。

^ldb-introduction-0060

<!-- id: ldb-introduction-0061 -->

本书还设有附录，其中包括推荐软件和游戏引擎的[**工具** ](https://book.leveldesignbook.com/appendix/tools.md)清单，以及更多关卡设计[**素材与资源**](https://book.leveldesignbook.com/appendix/resources.md)的链接（免费模型与纹理、其他关卡设计书籍推荐等）。最后，我们强烈建议你加入关卡设计[**社区**](https://book.leveldesignbook.com/appendix/communities.md)，因为书本无法回应你的爱。

^ldb-introduction-0061

<!-- id: ldb-introduction-0062 -->

![[书架/01-书籍/The Level Design Book/资料/附件/e80a697ef4337e4144f9a844.jpg]]

*ustwo Games 开发的《Alba》早期开放世界白盒的编辑器截图；图片由 Jessie Van Aelst 提供*

^ldb-introduction-0062

<!-- id: ldb-introduction-0063 -->

## 接下来做什么？

^ldb-introduction-0063

<!-- id: ldb-introduction-0064 -->

* **初学者：**先整体了解[流程](https://book.leveldesignbook.com/process/overview.md)，尤其是[前期制作](https://book.leveldesignbook.com/process/preproduction.md)、[布局](https://book.leveldesignbook.com/process/layout.md)和[白盒](https://book.leveldesignbook.com/process/blockout.md)。然后选一个[工具](https://book.leveldesignbook.com/appendix/tools.md)，加入关卡设计[社区](https://book.leveldesignbook.com/appendix/communities.md)，接着就*动手做地图吧。*
* **有一定经验的读者：**阅读一些专题内容，例如[节奏](https://book.leveldesignbook.com/process/preproduction/pacing.md)、[玩家流动](https://book.leveldesignbook.com/process/layout/flow.md)、[平衡](https://book.leveldesignbook.com/process/combat/balance.md)、[体量设计](https://book.leveldesignbook.com/process/blockout/massing.md)、[尺度参数](https://book.leveldesignbook.com/process/blockout/metrics.md)和[光照](https://book.leveldesignbook.com/process/lighting.md)。这些主题在大多数在线关卡设计教程中往往被忽略。
  * 我们也明确[反对“引导线”](https://book.leveldesignbook.com/process/blockout/massing/composition.md)，并[反对形状心理学／色彩心理学](https://book.leveldesignbook.com/process/env-art/psychology.md)，认为这些理论要么具有误导性，要么不起作用，要么对关卡设计师的帮助有限。
* **经验丰富的读者：**阅读我们从批判视角展开的设计[案例研究](https://book.leveldesignbook.com/studies/overview.md)，或许还可以贡献一些你自己的研究。

^ldb-introduction-0064
