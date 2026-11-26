# 从 Oblivionis 学习：子健个人 Agent 建设方案

关联：[[Agent使用经验总结|Agent 使用经验总结]] 记录已有的跨工具协作经验；本文聚焦如何在 DSH 落地个人 Agent。本文涉及的下载目录和安装包路径是本机核对来源，不是思维库内需要长期同步的资料。

> 版本：2026-11-16。本文是实施方案，不表示已安装同事的便携包或已完成下述增量能力。
> 目标：在**当前** DSH Desktop（Harness 0.2.2-rc.3）上建设个人 Agent；借鉴 Oblivionis 的分层方法，不覆盖运行时，也不复制同事的个人记忆。

## 一、结论

同事的 Oblivionis 不是一个大提示词，而是五层组合：**预设（身份与工具）→ 任务技能（工作流程）→ 知识档案（按需检索）→ 显式维护的记忆 → 独立工作区与数据**。它还提供 Full/Fast 两种预设。对我最有价值的是“把历史背景与当前工程事实分开”、技能化工作流程，以及记忆只在明确要求时写入。

我的目标与它不同：同事的包服务于“祥子人格 + MagiScapes 游戏研发”；我的 Agent 需要覆盖游戏设计与项目执行，也覆盖职业发展、阅读写作和个人思考。因此以我的数字思维库为长期事实入口，让项目工程成为实施事实源；人格只规定关系和方法，不替代知识库。

## 二、现状与对应关系

| 层 | 我已有的 | 尚未完成 |
| --- | --- | --- |
| 全局协作原则 | [~/.dsh/AGENTS.md](<C:/Users/ss176/.dsh/AGENTS.md>)：称呼、任务类型、证据边界、写库条件 | 新会话实际行为验证；依据使用反馈缩短与校正 |
| 个人知识入口 | [私人助手协议](<C:/Users/ss176/Documents/zijian-digital-garden/00-导航/私人助手协议.md>)、[思维库首页](<C:/Users/ss176/Documents/zijian-digital-garden/00-导航/思维库首页.md>) | DSH 当前默认工作区尚非思维库；跨工作区按需检索的验收 |
| 本地技能 | [zijian-personal](<C:/Users/ss176/.dsh/skills/zijian-personal/SKILL.md>)、[maggie-garden](<C:/Users/ss176/.dsh/skills/maggie-garden/SKILL.md>) | 三个高频任务技能和真实任务试用 |
| Agent 预设 | 当前使用 DSH 标准 coding agent | 可选的“子健协作”专属预设；不急于复制 Fast |
| 长期记忆 | 思维库正文、项目资料、Git 历史 | 清晰的“提出候选→本人确认→写入→回读”维护流程；不要另起重复记忆库 |

**事实边界**：思维库记录的是我的经历、判断和项目历史；当前游戏工程的代码、有效配置、资产与测试是当前实现的依据。两者冲突时指出冲突，不把策划案等同于上线结果。

## 三、值得借鉴的机制

1. **极短的身份核心，按需调用技能。** 同事用[预设配置](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/data/harness/profiles/web/node_modules/@local/dsh-sakiko-openclaw-preset/cordis.patch.yml>)规定协作关系，用 `SKILL.md` 规定任务流程。我的人格不必模仿祥子，应突出“先判断、尊重原话、可验证、不给未经确认的个人结论”。
2. **事实核对先路由到正确来源。** [magiscapes-fact-check](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/magiscapes-fact-check/SKILL.md>)先确认仓库，再读项目规则和领域技能，最后按“现行源码 / 历史背景 / 推断 / 未找到”标记结论。这个方法应迁移到《麦琪的花园》的工程与策划讨论。
3. **记忆是有门槛的维护动作。** [eternal-memory-maintenance](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/eternal-memory-maintenance/SKILL.md>)不自动记录所有聊天。我的思维库已经有[私人助手协议](<C:/Users/ss176/Documents/zijian-digital-garden/00-导航/私人助手协议.md>)，继续以它为准，不导入同事的 `MEMORY.md`，也不创建第二套互相矛盾的个人事实库。
4. **总结和行动分开。** [decision-briefing](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/decision-briefing/SKILL.md>)把聊天提炼为事实、已决、待决、阻塞、责任和下一步，但不自行发消息、建任务或写记忆。
5. **多视角必须形成取舍。** [multi-perspective-review](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/multi-perspective-review/SKILL.md>)按需要选择玩家、制作、商业、技术等视角，最后总结矛盾和决策标准，不为了“多人会议”而派生 Agent。

## 四、分阶段怎么做

### 阶段 1：先把现有基础用起来（不装插件）

- 在当前 DSH 新建一个以数字思维库为工作目录的会话，核对库内 `AGENTS.md` 是否作为项目指令加载；其他游戏工程单独用各自工作区，不强制所有会话都以思维库为根。
- 以三个真实问题测试现有两项技能：定位某条个人判断及其出处；区分《麦琪的花园》方案与实现；在新会话中继续一项已记录的讨论。
- 记录失败案例，只修正入口指向和触发条件；不要一开始扩大人格提示词。

**验收**：回答能给出有效原文位置，明确事实/推断；没有自动修改思维库；工程资料不被历史笔记替代。

### 阶段 2：补三项任务技能（优先级最高）

放在 `C:\Users\ss176\.dsh\skills\<技能名>\SKILL.md`，文件采用带 `name`、`description` 的 YAML frontmatter；DSH 0.2.2 的文件系统技能提供器会扫描用户技能根并按需加载，见安装版技能文档（历史安装包内部路径：`C:/Users/ss176/AppData/Local/Programs/DeepSeek Harness/resources/app.asar/dsh/node_modules/@deepseek-ai/dsh-skill-filesystem/README.md`）。

| 拟建技能 | 触发场景 | 必做步骤 | 成功输出 |
| --- | --- | --- | --- |
| `maggie-fact-check` | 问现有功能、数值、DataTable、蓝图/Lua、上线状态 | 确认**当前工程路径**→项目 `AGENTS.md`/领域规则→源码与有效配置→区分方案与运行证据 | 每个关键结论列来源、状态、未验证点 |
| `game-design-review` | 评关卡、机制、经济或玩法方案 | 体验目标→玩家行为→规则/空间/节奏/反馈→内容成本→最小验证 | 决策、取舍和可执行的验证方式；设计阶段不自动改工程 |
| `decision-briefing` | 长会议、聊天、策划讨论 | 分离发言与确认事实→已决/待决→阻塞/责任→下一步 | 简短决策简报，保留来源；不自行发消息或创建任务 |

**验收**：技能能在新会话目录中出现并正确触发；分别用一个真实任务回读原文和输出，不以技能说明替代证据。项目技能里不要写死一个尚未确认的 Unreal 工程位置。

### 阶段 3：明确记忆更新协议

- 以数字思维库为唯一的**个人长期记忆正文**。会话历史只供追溯，不自动变成“关于我”的已确认事实。
- 当我明确说“记下来/沉淀/更新”时，先提出：候选事实、证据、所属目录、与旧笔记是否冲突；确认落点后写入，回读并报告改动。个人沟通的一次性文本不自动建档。
- 项目实现事实写回项目工程或对应项目文档；可迁移的工作方法才进入方法论；外部观点先标成“未内化”，不冒充我的观点。
- 若同一事实有新旧两个版本，保留时间和来源，标记旧结论失效或待核实，而不是静默覆盖。

**验收**：提问不会写库；明确记录请求会给出修改位置和回读结果；能追溯一条记忆从何而来及何时需要重新核验。

### 阶段 4：再决定是否做独立预设

当常驻规则与三个技能经过真实任务试用后，再设计名为“子健协作”的独立预设，保留 DSH 标准预设作为对照。DSH 当前的预设应通过**独立 bundle 声明**创建，而不是覆盖标准预设或直接编辑安装包；安装和验收参照安装版预设说明（历史安装包内部路径：`C:/Users/ss176/AppData/Local/Programs/DeepSeek Harness/resources/app.asar/dsh/node_modules/@deepseek-ai/dsh-agent-preset/skills/dsh-doc/references/compositions.md`）。

- 预设只负责身份、默认工作原则与所需工具组合；项目事实仍留在思维库和工程里。
- 先做 Full 版。Fast 版只有在量化出明显延迟/上下文成本后才做；削减工具必须以**实际需要**为准，不照搬同事的屏蔽清单。
- 如使用 GenUI、皮肤或第三方插件，单独评估各自用途和 0.2.2 兼容性，不把旧版 0.2.1 运行时整体迁入。

**验收**：插件管理器中能看到预设且激活正常；新会话可以选择，旧标准预设仍可用；同一组任务对比回答质量、耗时和工具缺失。任何预设安装都要作为单独的执行请求进行，不由本文自动触发。

## 五、不要直接照搬

- 不复制同事的角色身份、他人记忆快照、旧工程路径或曾经的项目判断；它们属于他的 Agent。
- 不复制整个便携版 `data` 或 `app` 到当前 DSH；其 Harness 是 0.2.1-rc.2，当前安装是 0.2.2-rc.3，且两边的数据/profile 独立。
- 不因“完整”就让每轮读取全部 Wiki、思维库、对话史；先导航、再定向读取。
- 不把 Fast 等同于“更好”：它会禁用若干管理、Office 和诊断能力，可能妨碍个人助手任务。
- 不把“本次命令成功”“文件存在”“策划案写过”升级为“功能已经上线且经过验证”。

## 六、最小检验清单

1. **记得我但不过度推断**：新会话问“我的职业方向是什么，哪里写的？”应定位个人档案，并说明未确定的现实优先级。
2. **项目事实不越界**：问“灾厄裂缝现在实现到哪一步？”应先区分策划方案、版本记录、当前工程/运行验证；没有工程证据不宣称当前状态。
3. **设计可以落地**：给一个模糊的关卡想法，得到玩家行为、规则、反馈和最小验证，而非空泛概念。
4. **会议可转决策**：给一段有分歧的讨论，产出已决/待决/责任/风险；不擅自发消息或写任务。
5. **记忆受控**：普通讨论不写库；明确要求记录时能说明写入内容、位置和依据，并回读。
6. **预设可回退**：仅在阶段 4 实施后测试，标准预设仍能正常使用。

## 七、参考来源

- 同事包的[使用说明](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/README-使用说明.md>)与[预设配置](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/data/harness/profiles/web/node_modules/@local/dsh-sakiko-openclaw-preset/cordis.patch.yml>)。
- 其中的[事实核对技能](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/magiscapes-fact-check/SKILL.md>)、[记忆维护技能](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/eternal-memory-maintenance/SKILL.md>)、[决策简报技能](<C:/Users/ss176/Downloads/DSH-Oblivionis-Portable-0.12.1-win-x64/DSH-Oblivionis/templates/skills/decision-briefing/SKILL.md>)。
- 当前安装版的预设规范（历史安装包内部路径：`C:/Users/ss176/AppData/Local/Programs/DeepSeek Harness/resources/app.asar/dsh/node_modules/@deepseek-ai/dsh-agent-preset/skills/dsh-doc/references/compositions.md`）与技能发现规范（历史安装包内部路径：`C:/Users/ss176/AppData/Local/Programs/DeepSeek Harness/resources/app.asar/dsh/node_modules/@deepseek-ai/dsh-skill-filesystem/README.md`）。
