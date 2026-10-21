# DT_Items Icon 命名对照表

[飞书原件](https://autogame.feishu.cn/wiki/KVo6w7iv7iR8V0k8yCzcgd2snec) · [DOCX 备份](../原始导出/DT_Items Icon 命名对照表--c4e5fb066cf7.docx)

数据来源：`Tool/Table/Items/DT_Items.json`。



**筛选：** `Icon` 非空且非 `None`，且整条路径中不包含子串 `icon`（忽略大小写）。



**当前范围：** 仅保留「产出途径」不为 `无` 的条目。



**候选：** `Content/` 下与当前引用「同主干 + `_icon`」命名的 `.uasset`（文件名不含扩展名，多个时用顿号 `、` 连接）。若无匹配则列为 `—`。



**产出途径：** 根据导出表交叉检查（不写任务/合成等非表内来源）：



- **掉落表**：`Tool/Table/Items/DT_ItemDropData.json` 中 `ItemDropEntries` 出现该 `ItemID`；
- **商店购买**：仅 `Tool/Table/Store/DT_Store.json` 的 `ItemID`（上架可买）。`DT_ItemPrice` 为玩家向商店**售卖**回收价，不计入本列；
- **可拆除返还自身**：`DT_PlaceableItem` 同 `ItemID` 且 `DropID==0`，且 `CanBeDemolition` 为 `true`；`DT_Items.ItemTags` 含 `TopDown.Items.NotDestroyable` 的不可破坏物不计入。

| ItemID | 物品名字 | 当前表中引用（无 icon 子串） | 项目中含 icon 的候选 | 产出途径 |  |
|-|-|-|-|-|-|
| 4010090 | 礼堂红长椅 | T_Pew_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010105 | 酿酒桶 | T_Barrel_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010107 | 乡村酒架 | T_WineRack_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010108 | 柴堆 | T_WoodPile_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010109 | 镜子 | T_Mirror_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010110 | 椰枣衣柜 | T_Wardrobe_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010115 | 橡木小柜 | T_SmallCabinet_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010116 | 乡村酒柜（空） | T_GoodsShelf_Furniture_1_Sprite | — | 有（可拆除返还自身） |  |
| 4010117 | 乡村酒柜（宽） | T_GoodsShelf_Furniture_2_Sprite | — | 有（可拆除返还自身） |  |
| 4010118 | 木制厨房桌 | T_KitchenTable_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010121 | 人鱼喷泉 | T_MermaidFountain_Furniture_Sprite_0 | — | 有（可拆除返还自身） |  |
| 4010122 | 草坪喷泉 | T_LawnFountain_Furniture_Sprite_0 | — | 有（可拆除返还自身） |  |
| 4010123 | 装备模特 | T_Mannequin_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010124 | 公园石泉 | T_StoneFountain_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010126 | 冰晶摆件 | T_OreDecoration_Furniture_1_Sprite | — | 有（可拆除返还自身） |  |
| 4010129 | 酒桶 | T_Barrel_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010130 | 婚礼长椅 | T_CampBench_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010131 | 原木凳 | T_RoundWoodStool_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010132 | 木制椅子 | T_TableChair_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010133 | 白色椅子 | T_WhiteDiningSet_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010134 | 婚礼木制拱门（左） | T_WoodenArchway_WedScene_Left_Sprite | — | 有（可拆除返还自身） |  |
| 4010135 | 婚礼木制拱门（右） | T_WoodenArchway_WedScene_Right_Sprite | — | 有（可拆除返还自身） |  |
| 4010140 | 霜塔松花树 | T_Frost_Pine_Sprite | — | 有（可拆除返还自身） |  |
| 4010148 | 乡村书柜 | T_Bookcase_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010157 | 雪人装饰物 | T_Ice_Snow_Man_1_Sprite | — | 有（可拆除返还自身） |  |
| 4010189 | 魔王宝座 | T_DevilThrone_Sprite | — | 有（可拆除返还自身） |  |
| 4010190 | 魔王火把 | T_DevilTorch_Sprite_0 | — | 有（可拆除返还自身） |  |
| 4010191 | 断剑 | T_BrokenSword_Sprite | — | 有（可拆除返还自身） |  |
| 4010195 | 地下居民墙 | T_UndergroundDwellerHut_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010201 | 装甲碎片 | T_TatteredArmorB_Sprite | — | 有（可拆除返还自身） |  |
| 4010202 | 破损装甲 | T_TatteredArmorD_Sprite | — | 有（可拆除返还自身） |  |
| 4010203 | 破损装甲堆 | T_TatteredArmorF_Sprite | — | 有（可拆除返还自身） |  |
| 4010205 | 帐篷 | T_TentA_Sprite | — | 有（可拆除返还自身） |  |
| 4010206 | 破损的帐篷 | T_TentB_Sprite | — | 有（可拆除返还自身） |  |
| 4010221 | 坐垫 | T_CushionA_Sprite | — | 有（可拆除返还自身） |  |
| 4010222 | 草垛 | T_HaystackA_Sprite | — | 有（可拆除返还自身） |  |
| 4010224 | 残破水井 | T_BrokenWell_Sprite | — | 有（可拆除返还自身） |  |
| 4010236 | 破损英雄石像 | T_BrokenAncientHeroStatue_Sprite | — | 有（可拆除返还自身） |  |
| 4010239 | 太阳伞 | T_Umbrella_WedScene_Sprite | — | 有（可拆除返还自身） |  |
| 4010244 | 雪原石头-小 | T_SnowFieldStone_A_Sprite | — | 有（掉落表） |  |
| 4010246 | 覆雪的残破水井 | T_SnowFieldBrokenWell_Sprite | — | 有（可拆除返还自身） |  |
| 4010249 | 雪地红色灌木 | T_SnowFieldRedShrub_Sprite | — | 有（可拆除返还自身） |  |
| 4010250 | 雪地绿色灌木 | T_SnowFieldShrub_Sprite | — | 有（可拆除返还自身） |  |
| 4010253 | 覆雪雪地石灯 | T_SnowFieldStoneLamp_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010258 | 损坏木桶 | T_DamagedBarrel_Sprite | — | 有（可拆除返还自身） |  |
| 4010259 | 普通麻袋 | T_BurlapSack_Sprite | — | 有（可拆除返还自身） |  |
| 4010260 | 装着铁制品的木箱 | T_IronCrate_A_Sprite | — | 有（可拆除返还自身） |  |
| 4010282 | 矮人圆桌 | T_DwarfRoundTable_Sprite | — | 有（可拆除返还自身） |  |
| 4010283 | 松木水墨屏风 | T_PineInkScreen_Sprite | — | 有（可拆除返还自身） |  |
| 4010302 | 平原石柱 | T_WhiteStalagnate_Relic_4_Sprite | — | 有（可拆除返还自身） |  |
| 4010303 | 丛林石柱 | T_JungleStonePillar_A_Sprite | — | 有（可拆除返还自身） |  |
| 4010308 | 白色花田A | T_Flower_A1_Sprite | — | 有（可拆除返还自身） |  |
| 4010309 | 白色花田B | T_Flower_A2_Sprite | — | 有（可拆除返还自身） |  |
| 4010310 | 黄色花田 | T_Flower_A3_Sprite | — | 有（可拆除返还自身） |  |
| 4010311 | 蓝色花田 | T_Flower_A4_Sprite | — | 有（可拆除返还自身） |  |
| 4010312 | 红色花田 | T_Flower_A5_Sprite | — | 有（可拆除返还自身） |  |
| 4010313 | 紫色花田 | T_Flower_A6_Sprite | — | 有（可拆除返还自身） |  |
| 4010314 | 粉色花田 | T_Flower_A7_Sprite | — | 有（可拆除返还自身） |  |
| 4010315 | 大型白色花田A | T_Flower_B1_Sprite | — | 有（可拆除返还自身） |  |
| 4010316 | 大型红色花田 | T_Flower_B2_Sprite | — | 有（可拆除返还自身） |  |
| 4010317 | 大型黄色花田A | T_Flower_B3_Sprite | — | 有（可拆除返还自身） |  |
| 4010318 | 大型白色花田B | T_Flower_B4_Sprite | — | 有（可拆除返还自身） |  |
| 4010319 | 大型紫色花田 | T_Flower_B5_Sprite | — | 有（可拆除返还自身） |  |
| 4010320 | 大型粉色花田 | T_Flower_B6_Sprite | — | 有（可拆除返还自身） |  |
| 4010321 | 大型白色花田C | T_Flower_B7_Sprite | — | 有（可拆除返还自身） |  |
| 4010322 | 大型黄色花田B | T_Flower_B8_Sprite | — | 有（可拆除返还自身） |  |
| 4010323 | 大型蓝色花田 | T_Flower_B9_Sprite | — | 有（可拆除返还自身） |  |
| ~~4010338~~ | ~~冻头骨化石~~ | ~~T_AncientRemains_A_Sprite~~ | ~~—~~ | ~~有（可拆除返还自身）~~ |  |
| ~~4010339~~ | ~~冻肋骨化石~~ | ~~T_AncientRemains_B\_\_Sprite~~ | ~~—~~ | ~~有（可拆除返还自身）~~ |  |
| ~~4010340~~ | ~~冻脊椎化石~~ | ~~T_AncientRemains_c_Sprite~~ | ~~—~~ | ~~有（可拆除返还自身）~~ |  |
| 4010341 | 雪地深色灌木 | T_DarkBush_Sprite | — | 有（可拆除返还自身） |  |
| 4010345 | 尖石拱门 | T_SharpStoneGate_Sprite | — | 有（可拆除返还自身） |  |
| 4010357 | 干涸古井 | T_DryWell_Sprite | — | 有（可拆除返还自身） |  |
| 4010370 | 生铁路灯 | T_IronStreetlamp_Furniture_Side_Sprite | — | 有（可拆除返还自身） |  |
| 4030027 | 女巫魔药炉 | T_Smelter_Furniture_1_Sprite | —、 | 有（商店购买、可拆除返还自身） |  |
| 4050002 | 酒馆沙龙门 | T_SaloonDoors_Furniture_1_Sprite | — | 有（可拆除返还自身） |  |
| 4050020 | 矮人石门 | T_DwarfStoneDoor_A_Sprite | — | 有（可拆除返还自身） |  |
| 4050021 | 矮人城堡大门 | T_DwarfKeepGate_A_Sprite | — | 有（可拆除返还自身） |  |
| 4060002 | 博物馆展示台 | T_DisplayCasework_Furniture_Sprite | — | 有（可拆除返还自身） |  |
| 4010286 | 紫色花朵 |  |  | 有（可拆除返还自身 |  |
| 4010287 | 蓝色花朵 |  |  | 有（可拆除返还自身 |  |
| 4010288 | 红色花朵 |  |  | 有（可拆除返还自身 |  |
| 4010289 | 白色花朵 |  |  | 有（可拆除返还自身 |  |
| 4010290 | 绿色花朵 |  |  | 有（可拆除返还自身 |  |



*共 127 条*



*更新时间：2026-06-1 11:47（UTC+8）。*
