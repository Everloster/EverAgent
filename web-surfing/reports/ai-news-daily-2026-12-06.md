---
title: "AI 行业日报 · 2026-12-06"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-06"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月6日

今天先看三件事。

- Anthropic 与 OpenAI 在 12月5日分别发布了[内容一致的联合声明](https://www.anthropic.com/news/joint-statement-cryptography)。两家公司写，近几个月在测试未发布模型时，各自独立发现保护互联网的部分密码学存在弱点；弱点在底层数学中，而且一直存在。声明称，这些发现不影响 NIST 的后量子标准，对公众也不是即时威胁。

- 美国证交会检索系统显示，英伟达在 12月4日提交了编号为 0001045810-26-000095 的 NT 10-Q（延迟申报通知）。本期未能打开证交会档案中的全文（返回 403）。[TechCrunch 12月4日晚间的报道](https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/)根据该通知写，公司错过常规 10-Q 期限，并披露财务报告内部控制存在重大缺陷。这是对[昨日日报](./ai-news-daily-2026-12-05.md)尚未核到官方文件时的后续。

- OpenAI 公开数学仓库 [openai/math](https://github.com/openai/math) 的[更新记录](https://github.com/openai/math/blob/main/history.md)写，12月4日新增六篇关于“怪异四维球面与光滑庞加莱猜想”的手稿，并称配套的 Lean 证明表明：存在一个与标准四维球面同胚、但并非微分同胚的光滑四维流形。这是项目方对自己结果的表述，不是数学共同体已经完成的核验。

## Anthropic 与 OpenAI 联合声明：测试未发布模型时发现互联网密码学弱点

[Anthropic](https://www.anthropic.com/news/joint-statement-cryptography)与 [OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/) 的声明都署期为 12月5日，正文几乎相同。它们写，两家实验室在测试未发布模型时分别发现了上述弱点，并已迅速向美国政府报告，此后一直密切合作，包括就披露内容和时机进行协商。声明称，政府在[12月2日的公告](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)中提到了这些发现。相关政府建议已在[12月3日日报](./ai-news-daily-2026-12-03.md)写过。

两家公司表示，支持加快转向后量子密码，因为新标准依赖不同的数学原理，并不共享这些弱点；还写明，这些弱点与 [Anthropic 近期关于格密码的公开材料](https://github.com/anthropics/formal-math/tree/main/lattices)无关。声明说，人工智能进展很快，美国实验室也不是唯一的研究机构；两家公司正把自身系统的迁移从数年之后大幅提前到 2027 年上半年，关键系统会更早完成。

它们还写，测试模型的密码学能力是为了在发布前了解其本领，并给防御方留出时间。声明引用图灵奖得主 Shafi Goldwasser[本周的文章](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)称，放慢正当研究并不能阻止对手做出类似发现。两家公司表示，已限制对这些发现的访问，加强了最强模型周边的安全，也不会公布方法或精确的发现时间线；同时正提高商业模型和内部模型的防护，以免它们被用来对广泛使用的密码学发展新的攻击。声明没有给出被削弱算法的名称、影响范围或可复现细节，因此不能据此写成某一种具体算法“已被公开攻破”。

## 英伟达提交延迟申报通知，披露财务报告内控存在重大缺陷

美国证交会全文检索在本期返回了英伟达这条 NT 10-Q 的元数据：提交日期为 2026-12-04，accession 编号 0001045810-26-000095，文件名为 `q3fy27nt10-q.htm`。访问证交会档案和 data.sec.gov 仍返回 403，提示来自未声明的自动工具，因此本期仍不能直接引用通知原文。英伟达[新闻室](https://nvidianews.nvidia.com/)在本期打开时，也未见关于推迟 10-Q 或内控缺陷的公告。

TechCrunch 的报道署期为 12月4日 17:29（太平洋时间，即北京时间 12月5日 09:29），晚于昨日早晨的采集窗口。文章写，财务长 Colette Kress 提交了延迟申报通知，公司预计在五天宽限期内、也就是 12月9日前提交 10-Q。报道称，通知写明董事会仍在调查首席执行官黄仁勋与 Megaspeed 一名前高管的关系，并在调查“这种关系是否导致违反美国法律或公司政策”；同时也在查看前销售负责人 Ajay Puri 与 Super Micro Computer 一名前销售负责人的关系，以及是否存在违反出口管制规则的情况。这些都是媒体对通知内容的转述，不是已经判定的违法结论。

同一篇报道还引述通知称，公司发现财务报告内部控制存在重大缺陷，其中一个原因是“高层管理人员未能营造适当的高层基调”，因而没有设计和维持有效的控制环境；高级管理人员未按政策申报可能造成利益冲突外观或实际冲突的关系；涉及“前高管”的内部举报也未上报给适当人员。通知还写，公司正重新评估部分运往中国台湾地区的受控产品是否符合美国规则，并在近期国会听证后复查相关披露。TechCrunch 写，通知称这些缺陷尚未造成既有财务报表的错报，但此前认为内控有效的结论、以及审计师普华永道对那些控制的意见，都不应再被依赖；在问题修复之前，未来季报或年报中的重大错报可能无法被及时防止或发现。以上内容均以该报道对通知的转述为限。

## OpenAI 数学仓库新增六篇手稿，声称构造出怪异四维球面

[openai/math 仓库的更新记录](https://github.com/openai/math/blob/main/history.md)在 12月4日条目下写道，新增的六篇手稿同属第 381 组，主题是怪异四维球面与光滑庞加莱猜想。记录称，这些手稿给出两条构造怪异四维球面的路径，一条使用 Khovanov 同调，另一条使用非阿贝尔单极子，并还涉及光滑打结、Yamabe 不变量和连通和。更新记录接着写：“配套的 Lean 证明表明，存在一个与标准四维球面同胚、但并非微分同胚的光滑四维流形。”

仓库[说明](https://github.com/openai/math)把这些文稿定位为由未具名内部模型产出的数学手稿和证明材料，并认为它们更宜被看作原始研究数据，而不是已经打磨完成的学术论文；项目方表示，在署名、优先权和并行工作上完全尊重数学共同体的判断。说明还写，不同结果的核验进度不一，并非全部配有 Lean 形式化，未形式化的结果可能有问题。本期没有把这六篇手稿或 Lean 证明当作已经成立的定理来写，也没有独立核验形式化范围是否覆盖全部声称。

## 亚马逊发布 Chronos-3，官方称文本上下文平均可降低约 30% 预测误差

亚马逊科学 12月4日的[博客](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)宣布发布时间序列基础模型 Chronos-3，署名为 Chronos 团队。官方写，该模型可以用自然语言来引导预测，例如在电力负荷预测中说明次日是复活节星期一。文章称，Chronos-3（Large）在 fev-bench、GIFT-Eval 和 TIME 三项基准上排第一；Chronos-3（Base）在 90% 的任务上优于 Chronos-2；系列共有 Tiny、Mini、Small、Base 和 Large 五个尺寸，连最小的 Tiny 也优于 Chronos-2。这些都是官方自报的基准结果，不是本期独立复现。

关于文本引导，文章写，模型用文本编码器把上下文变成前缀 token；训练时使用合成数据，再用受限词表描述事件，推理时由大语言模型把领域描述翻译成这套词表。官方称，在新基准 fev-text 上，使用文本上下文平均可把预测误差降低约 30%。文中举例还给出了单个场景里误差下降 53%、79%、92% 的数字，那是特定示例，不宜与上述平均值混写成同一个结果。博客还写，权重按 Apache-2.0 开放。文中与 Claude Opus 5.5、Haiku 5.5 比较的速度和成本数字，都以原文中的测试设定和定价时点为准。

## Replit 称已为平台上全部已发布应用启用后量子混合密钥交换

Replit 首席技术官 Luis Héctor Chávez 在 12月4日的[博客](https://replit.com/blog/encryption-y2k-moment)中写，在美国国家安全局 12月2日发布建议之前的那个周末，公司已把平台上每一个已发布应用切换为支持后量子加密的混合密钥交换，同时保留目前广泛使用的现有方案；因为应用由平台托管，用户不必自己操作。他写道，接下来会在浏览器和供应商支持新标准后，升级其余技术栈和内部系统；未来几周，安全扫描器也将开始发现并自动修复用户所建应用中的弱加密。这些是公司对自己平台变更的说明，不能外推成整个互联网已经完成迁移。文中把“Y2Q”时间表概括为最迟到 2027 至 2028 年，这是作者对政府建议的解读，具体口径仍以[12月3日日报](./ai-news-daily-2026-12-03.md)核过的官方声明为准。

## 热榜简述

GitHub 热榜数字以 09:17:30 读取完毕的完整页面为准，HTTP 响应日期为 09:17:31，当日页面共列出 14 个仓库。[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 当天约增加 1,600，总星约 134,838，增量最高，页面说明是一组供编程代理套用的品牌设计文档合集，页面未标明主要语言。[mattpocock/skills](https://github.com/mattpocock/skills) 约增加 1,125，总星约 340,506，昨日也在热榜前列，只是数字已变化。[thesysdev/openui](https://github.com/thesysdev/openui) 约增加 964，总星约 18,231。[Niko1221/Strata](https://github.com/Niko1221/Strata) 约增加 804，总星约 52,019，介绍为可在消费级硬件上运行大型模型的推理引擎。[Infisical/infisical](https://github.com/Infisical/infisical) 约增加 499，总星约 31,978。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点、个人评论或个人讨论，不是已核验的事实。

Daniel J. Bernstein 是密码学者，X 账号为 @hashbreaker，个人简介写他设计了 X25519、Ed25519、ChaCha20 等算法，并在 2003 年提出“后量子”这一说法。他在 12月5日 03:33 的[原帖](https://x.com/hashbreaker/status/2128935781896970639)中写，椭圆曲线安全有一个有趣之处：如果你已经破解了例如 NIST K-163、P-192、P-224 或 P-256，就有一种广为人知的方法，可以在一条帖子里向科学家证明这一点，而不必公开攻击方法本身。这是他在讨论“若真有破译，怎样才能令人信服地展示”，并不能理解成他已经公布了这样的证明，也不能写成上述曲线已被公开证实破解。

François Chollet 是 Keras 和 ARC-AGI 的创建者，Ndea 与 ARC Prize 联合创始人，著有《Deep Learning with Python》，X 账号为 @fchollet。他在 12月6日 02:43 的[原帖](https://x.com/fchollet/status/2129285542634570186)中写，椭圆曲线密码已被攻破或削弱；不超过 256 位的都应被视为不安全，并且可以用相当合理的计算量破解，因此攻击不仅在理论上可行，而且已经实际可行。他随后在讨论中还称，这不是对实验室模糊声明的解读，而是对促使声明出现的背景的说明，并且说这是事实而非他的个人意见。需要分开看：两家实验室的联合声明并没有写出“256 位及以下椭圆曲线已可被实际破解”这样的结论，也没有公布方法。他的判断仍是个人主张，不能当成对声明内容的官方补充。

Thomas H. Ptacek 是安全研究者，X 账号为 @tqbf，并以 Cryptopals 等密码学练习材料为人所知。他在 12月6日 02:57 起的一组[原帖](https://x.com/tqbf/status/2129288997642150032)中，讨论外界所说的曲线“n 的三次方根”类攻击可能是什么，并指向 Cryptopals 第 8 组练习；随后又谈到指数演算法（index calculus）等可能性。他在 03:12 的[另一条](https://x.com/tqbf/status/2129292763028128143)里还写，作为漏洞研究者、而不是眼下负责运维的人，若出现针对 ECDLP 密码学的重大新攻击，对他而言会是好消息。这些都是他对传闻中攻击形态的个人讨论和推测，不是对联合声明的官方解释，也不能用来确定真正被发现的是哪一种方法。

## 简讯

图灵奖得主、麻省理工学院数学教授 Shafi Goldwasser 在 12月4日为《财富》撰写的[评论文章](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)中写，就目前可见的证据而言，数字世界的数学基础并没有崩塌；她把新的人工智能工具看作发现“攻破密码系统需要什么”的机会。她还写，12月2日有关部门评估认为，最新的人工智能进展并未对所涉密码学构成即时而广泛的威胁；实验室私下披露的发现，与 Anthropic 已公开的格密码研究不是同一件事。文中关于负责任披露、不应放慢科学研究，以及后量子迁移、密码学多样性和敏捷性的主张，都是她的评论。文章注明她是 Duality Technologies 的联合创始人，该公司销售同态加密产品。

Google Research 在 12月3日的[博客](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)宣布 MedGemma 2 全面可用。官方写，它基于 Gemma 4，增加了原生的医学工具调用和依据引用能力，并提供两种规模：26B 的混合专家模型（每枚 token 激活 4B）以及有效参数为 4B 的 E4B，面向服务器和端侧。这则发布早于本期 48 小时窗口，且未写入 12月3日至 5 日的日报，这里仅作回溯，不把它当作今天的新头条。

技术随笔《[Yes, P-256 is probably cooked](https://www.int08h.com/post/how-cooked-are-your-keys/)》署期为 12月4日。作者根据近一周的公开信号推测，P-256 提供的安全强度可能明显低于人们长期假定的 128 位，但文中也写，目前没有公开论文说明 P-256 或椭圆曲线总体上究竟发生了什么。John D. Cook 12月5日的[博文](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)则讨论密码学传闻正在变得更具体。这两篇都是个人分析，不能当成对联合声明的官方注解。

Qwen4-35B-A3B、Kaplan 关于预训练损失限速的文章、OpenAI 收入与布罗克曼备忘录的媒体报道、黄仁勋听证与参议员质询、以及昨日尚未核到官方文件时对英伟达 10-Q 可能推迟的报道，已在[12月5日日报](./ai-news-daily-2026-12-05.md)写过。MiniMax M4、Cognition 融资、Cloudflare 后量子计划、Gemini 4 Live、国家安全局建议等，已在更早日报出现。Hacker News 上排名靠前的 Mistral Vibe 产品页，对应的是今年 5 月把 Le Chat 更名为 Vibe 之后的产品介绍，本期没有把它写成新的发布。AI Digest 中文版仍为 10月23日停更说明。本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:16:29 再次因能力选择失败而中断，报错与上期相同（`prepare_token_plan` 中 selected 为 None），本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 12月6日页在 09:16:26 至 09:16:28 用浏览器标识读取，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月6日）”，页面写明第 229 期，结构化数据中的发布时间为 2026-12-06T00:00:39.640Z（即北京时间 08:00:39）。GitHub 热榜完整页面在 09:17:30 读取完毕，共 14 条，响应头日期为 09:17:31，热榜数字以该时点的页面为准。Hacker News 官方 API 条目分数在 09:18:29 核对，响应头日期为 09:18:29。AI Digest 中文版约在 09:16 读取，仍为 10月23日停更说明。随后核 Anthropic 与 OpenAI 联合声明、证交会检索元数据、TechCrunch 对英伟达通知的报道、openai/math 更新记录、亚马逊科学与 Replit 官方博客、Goldwasser 在《财富》的评论，以及多位个人 X 原帖。证交会 EDGAR 与 data.sec.gov 返回 403；《金融时报》相关原文本期未能作为完整原文打开。英伟达新闻室未见对应公告。

Hacker News 官方 API 在 09:18:29 的前若干条及当时点数大致为：Your Attention Costs $100k（1006 分，与人工智能无直接关系）、Joint statement from Anthropic and OpenAI on recent advances in cryptography（874 分）、OpenSSH: "switch default key type generated to ECDSA NISTP384"（541 分，主要是密码学工程）、Mistral Vibe: The coding agent for chonky codebases（319 分，产品页并非本期新发布说明）、Anthropic is not living up to its ideals（260 分，个人评论）、RSS Still Works（230 分，与人工智能无直接关系）、Why not rewrite ESLint in Rust?（229 分，与人工智能无直接关系）、Yes, P-256 is probably cooked（210 分）、OpenBridge, a modern standard for industrial UIs（170 分）、DKIM was introduced at a unlucky time（170 分，主要是密码学史）、Brazil Sends Google the Bill for YouTube's Fake AI Doctors（149 分）、OpenEMR Electronic Health Record Platform Under Siege（127 分，与本期头条无直接关系）、Cryptography rumors are getting more specific（113 分）、The need for at least a third mobile OS option（106 分，与人工智能无直接关系）、AI-Driven Scam Economy（109 分）、Reinforcement Learning from Verifiable Rewards（102 分）。点数会变动，这里以 09:18:29 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:17:30 页面原样，响应头日期为 09:17:31；当日页面共 14 条）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 134,838 / +1,600 | 未标明 | 供编程代理套用的品牌设计文档合集 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 340,506 / +1,125 | Shell | 作者 `.agents` 目录中的工程技能 |
| [thesysdev/openui](https://github.com/thesysdev/openui) | 18,231 / +964 | TypeScript | 生成式界面的开放标准 |
| [Niko1221/Strata](https://github.com/Niko1221/Strata) | 52,019 / +804 | C++ | 面向消费级硬件的大模型推理引擎 |
| [Infisical/infisical](https://github.com/Infisical/infisical) | 31,978 / +499 | TypeScript | 开源的密钥、证书与访问管理平台 |
| [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code) | 77,295 / +397 | Python | 在多种编程工具中调用模型的项目，页面还写了免费额度等宣传语 |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 60,993 / +345 | TypeScript | 给编程代理用的 Chrome DevTools 接口 |
| [bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) | 91,317 / +307 | C++ | Bitcoin Core，与人工智能无直接关系 |
| [cursor/plugins](https://github.com/cursor/plugins) | 21,903 / +274 | TypeScript | Cursor 插件规范与官方插件 |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 81,227 / +181 | Python | 本地运行和训练大模型与扩散模型的界面 |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 137,648 / +173 | C++ | 用 C/C++ 做大模型推理 |
| [ArnasDon/wacrm](https://github.com/ArnasDon/wacrm) | 3,275 / +167 | TypeScript | 可自建的 WhatsApp 客户关系管理模板，与人工智能无直接关系 |
| [jundot/omlx](https://github.com/jundot/omlx) | 24,487 / +81 | Python | 面向苹果芯片的大模型推理服务 |
| [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | 2,398 / +14 | Python | Figma MCP 服务器使用指南 |

正文关键事实以 Anthropic 与 OpenAI 的联合声明、证交会检索到的 NT 10-Q 元数据、openai/math 更新记录和仓库说明、亚马逊科学与 Replit 官方博客，以及 Google Research 对 MedGemma 2 的博客为依据。英伟达通知的具体表述来自 TechCrunch 的转述，本期未能核到证交会全文。《财富》文章是 Goldwasser 的署名评论。热榜数字以 GitHub 热榜页和 Hacker News 官方 API 的当时取值为准。技术博客雷达脚本再次因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。AI Digest 仍停更，只核验一次。

</details>
