# AI 拼贴诗键盘

## 原始想法（子健）

在键盘上随便输入，软件生成一个词。继续输入时，它根据上一个词生成下一个词；删掉某个词再输入，就会生成一个新的词。希望实现成可以使用 API Key，也可接入 Codex、ChatGPT 的创作工具，而非游戏。

## 核心体验

用敲击代替精确输入，用选择代替独白。AI 不替作者写成整首诗：它提供词的材料，作者决定哪些留下、哪些舍弃，以及何时结束。一首诗的意义可以在这些选择之后才出现。

## 第一版交互（建议）

- 字母、数字等普通字符键：随机敲 2–5 个普通按键后，在光标末尾出现一个词；不显示确切倒计时，忽略按住不放产生的重复事件。
- Backspace：删掉前一个词，再敲键时生成不同词；回到删词前仍然保留的上下文。
- Enter：换行。空格：可保留间隔；标点和换行由作者掌握。
- 首词从词库中的意象随机抽取。后续词以前一个保留词为主，近期上下文为辅；允许跳跃、反差、感官联想。不要默认补全成完整句子。
- 支持复制、导出纯文本；本地保存当前诗稿。暂不做社交、评分、成品自动润色。
- UI 以安静的纸面为主，词语随着敲击出现；设置与编辑辅助放在边缘，不阻断流动。

## 生成机制（建议）

示例：雨 → 玻璃 → 迁徙 → 候车厅。删掉“候车厅”后，仍然根据“迁徙”产生不同的候选，例如“羽毛”“边界”。不保证语法正确，也不强迫押韵。

每次模型生成一小组候选，客户端按随机顺序取用，记住该上下文已经拒绝的词；候选只作为建议，不修改已经保留的词。低延迟优先。请求失效或用户在等待时删词，取消或丢弃对应结果，禁止旧词迟到后插入。仅在需要时补充候选；离线词库作为明确标注的模式，不冒充 AI。

## 实现方案（待开发、待验证）

本机运行的轻量工具：网页式编辑界面 + 本地 Node 后端。模型提供器隔离，可在设置中切换。

1. **API Key**：支持 OpenAI API，及遵守 OpenAI Chat Completions 兼容协议的接口；配置地址、模型、Key，密钥只保留在本机进程或安全存储，不写入诗稿或 Git。
2. **ChatGPT 账户**：优先采用官方 Sign in with ChatGPT 的本地应用授权流程。符合条件的 Plus/Pro 账号授权后，使用可用套餐额度进行符合条件的 Responses 请求；需要用户自己登录和同意权限。不读取 ChatGPT 对话，也不使用网页登录 Cookie。
3. **Codex**：可通过已安装的 Codex CLI 或 app-server 接入，使用该工具自身的登录与可用额度；限制为词语生成，不授予额外文件或命令访问。虚幻引擎的 Unreal Assistant 使用本地 ACP 代理对接 Codex，值得借鉴；MCP 是代理使用工具的协议，本身并不提供文本生成额度。专门的写诗应用以直连 Responses 为优先，Codex 适配为可选。
4. 先验证完全离线的输入、删除、换行、导出；再验证真实模型一次候选生成、删词重抽、快速敲键、切换模型、超时及额度不足。只有真实请求成功才标记相应连接可用。

## 验收

- 随机敲 2–5 次普通键后产生一个词；可以连续敲击，并控制行数。
- 删掉某词后重抽，不应立即得到一样的词；已保留的词不受影响。
- 不连接模型也可用本地词库试手感；界面明确显示当前生成模式。
- 接入模型后，响应不应阻塞编辑或在旧上下文中追加词语；失败有明确反馈。
- 作者可以将实际保留的文本复制或导出，不需要 AI 自动整理。

## 官方参考

- [OpenAI：本地应用 Sign in with ChatGPT](https://developers.openai.com/siwc/token-sharing-open-source)
- [OpenAI：Sign in with ChatGPT DevKit](https://github.com/openai/sign-in-with-chatgpt-devkit)
- [OpenAI：Codex CLI、SDK 与 app-server](https://developers.openai.com/blog/codex-as-a-platform)
- [Epic：Unreal Assistant 外部 AI 代理（ACP）](https://dev.epicgames.com/documentation/en-us/unreal-engine/run-external-ai-agents-in-the-unreal-assistant-panel-in-unreal-engine)

## 诗意与试验标准（补充）

子健强调最重要的是拼贴诗的诗味。可参考 [Cento Between the Ending and the End](https://poets.org/poem/cento-between-ending-and-end)、[Text Messages](https://poets.org/anthology/cento) 与 [Found Poem](https://poets.org/poem/found-poem/print)。生成不以辞藻堆叠为目标。让物件、动作、日常语汇与抽象词交错出现，保留适当跳跃；避免每次只是同义词、意象堆砌或顺滑续写。试验时让作者连续敲击和删词，观察是否愿意留下意外词，以及是否从所选材料中读出新关系。

## 中文现代拼贴诗参考（方向已由子健认可）

- [过氧化香柠冰、猫猫头发疯了吗等现代拼贴诗](https://www.digitaling.com/articles/1428314.html)：普通名词与反常动作的组合、语义突变，比密集的华丽意象更值得借鉴。
- [至彻黄昏、山本起司等旧书拼贴作品](https://www.digitaling.com/articles/260273.html)：从可感的物件转入陌生语境，让文字仍有日常的触感。
- 中文原作优先，外文现代拼贴诗仅补充；不使用古典集句作为本项目的目标风格。验收时不以模仿某个作者或套用流传名句为目标。

## 目前实现进度（2026-12-23）

Windows 本机独立工程已创建：AI拼贴诗键盘（Documents）。初版用本地网页界面；实际按键测试通过，删除后重新抽取会保留第一个词并出现不同的第二个词。API Key 适配器通过本机模拟服务测试，真实模型未验证；ChatGPT 官方 DevKit 已安装编译，需本人授权后验证推理。暂不把离线词库效果视为 AI 诗意已验收。

### 交互调整（12 月 23 日）

子健提出随机敲几次才出一个词，使过程像在打字。点点建议 Backspace 一键删整个词片而不是单字，避免把拼贴材料误当成拼写。暂按 2–5 次随机阈值实现。Codex CLI 已识别现有 ChatGPT 登录，但真实请求返回额度已用完，提示北京时间 02:42 后重试；不能算已验证 AI 生成。
