---
title: "AI 行业日报 · 2026-12-09"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-09"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月9日

今天先看三件事。

- Google 在 12月8日发布图像模型 [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)，主打精确编辑：可以点击或用提示词选中单个物体来修改，把平面图拆成背景、物体和文字等图层，并支持透明背景和按十六进制色值改色。这些能力描述来自 Google 官方博客，本期没有独立测试。

- Anthropic 在 12月8日的[更新日志](https://claude.com/changelog/cyber-safeguards-cryptanalysis)中写，从当天起，使用政策禁止用 Claude 开发破解广泛使用的密码学的新方法或改进方法，或求解其安全性所依赖的数学问题。扩展后的防护已在 Claude Opus 5.5、Fable 5.2 和 Mythos 5.2 上生效，适用于包括网络安全验证计划成员在内的所有客户。Anthropic 也承认，这些防护可能拦住一部分并不违规的工作。

- 英国人工智能安全研究所（AISI）12月8日发布[评测](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges)，称开源权重模型 Kimi K3.1 Pro 在三个新增的模拟网络靶场上，表现与 2026 年 6 月的闭源模型 Claude Mythos 5 相当，并称这是第一个达到这一水平的开源权重模型。研究所也写明，靶场比真实网络更容易被攻破，每个靶场只有 10 到 12 次尝试。

## Google 发布 Nano Banana 3：精确选中物体、拆分图层，Gemini 应用等开始推送

Google 博客 12月8日的[文章](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)由 Google DeepMind 的两位产品经理署名，页面署期为 12月8日，结构化数据中的发布时间为 2026-12-08T17:00:00+00:00（北京时间 12月9日 01:00）。这是 AIHOT 12月9日日报的头条，Hacker News 上该条在采集时为 818 分。

文章写，Nano Banana 3 能根据一次点击、涂画或文字描述，识别并分离物体的像素边界，只改这一个物体；可以把一张平面图拆成背景、物体和文字等图层，并补全被遮挡的部分；可以按指定的十六进制色值改色，生成透明背景，也能在接口或 Google Flow 中输出 SVG，让文字在矢量文件里继续编辑。Google 还称，多轮编辑和角色一致性有所改善，原生输出 1K 和 2K，可放大到 4K 和 8K。

可用范围按人群区分：所有人可在 Gemini 应用、Google 搜索和 Gemini Notebook 中试用；开发者可用 Gemini 接口付费层；Adobe、Figma Weave、Comfy 等第三方工具的集成正在陆续推出。Google 称，每张生成或编辑的图片都带有不可见的 SynthID 水印和 C2PA 内容凭证。以上功能和效果均为 Google 自述。

## Anthropic 禁止用 Claude 开发破解广泛使用的密码学的方法，称可能误拦部分合规研究

Anthropic 的 Claude 更新日志有一条署期为 12月8日的[条目](https://claude.com/changelog/cyber-safeguards-cryptanalysis)，标题为“Updates to our Usage Policy and cyber safeguards for cryptanalysis”。条目写，公司扩展了网络安全防护并更新使用政策，以应对先进模型“加速提升的数学能力”；两项改动都聚焦于防止有人推进破解现实系统中广泛使用的密码学的方法。

具体范围包括：针对当今标准算法、其后量子替代方案的攻击，以及针对安全通信协议设计的攻击。Anthropic 称，新防护预计影响不到 0.006% 的 Opus 会话；受影响的请求不久会归入“cryptanalysis”类别。它同时说明，改动无意限制给应用加密、开发非密码学的量子算法，或修复密码学代码中的缺陷；但可能拦住新密码的设计，以及与之重叠的数论、计算复杂性等数学研究，也可能误判合规工作。

TechCrunch 12月8日的[报道](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/)（发布于 2026-12-08T19:45:07+00:00，北京时间 12月9日 03:45）把这一变化放在过去一周的背景中：国家安全局 12月2日呼吁转向后量子密码，Anthropic 与 OpenAI 12月5日发表联合声明。两家公司的联合声明已在[12月6日日报](./ai-news-daily-2026-12-06.md)写过，路透社关于国家安全局拟限制人工智能密码学研究的报道已在[12月7日日报](./ai-news-daily-2026-12-07.md)写过。

密码学者 Paul Grubbs 12月8日在个人网站发表[长文](https://web.eecs.umich.edu/~paulgrub/essay.html)，认为限制大语言模型用于密码学研究，长期可能对公开的密码学研究造成灾难性后果。Hacker News 上该文在采集时为 180 分。这是个人观点，文章本身也承认推动限制的安全担忧是合理的。

## Meta 发布 Muse Ember 1.1：官方称能力提升，每项任务成本约为上一代的一半

Meta 研究博客 12月8日的[文章](https://research.meta.ai/blog/muse-ember-1-1)页面署期为 12月8日。文章写，Muse Ember 1.1 在智能体、编码和多模态任务上比 Muse Ember 1.0 更强，每项任务成本约为一半，适合作为子智能体，由 Muse Wonder 这类更大的模型负责规划。

文章引用 Artificial Analysis Intelligence Index v5.0.2（12月8日发布）称，Muse Ember 1.1 在最高推理强度下得分 40.8，每项任务成本 0.077 美元；图中 Muse Ember 1.0 的两个点分别为 34.2 分、0.116 美元和 36.1 分、0.136 美元，成本按各模型标价计算。这些是第三方榜单数据，由 Meta 转述。

价格方面，Meta 称缓存输入读取降价 50%，新输入和输出 token 降价 30%，并取消长上下文加价；标价为每百万输入 token 0.07 美元、每百万输出 token 0.35 美元。原文同一处既写“12月15日前免费”，又写“一周后”开始按上述价格计价，两种说法并列，本期无法判断是否指同一天。模型当天在 Muse Code 和 Meta Model API 可用，页面未提到开放权重。

## 多伦多大学博士生用 Claude 在公开望远镜档案中找到新的矮行星候选体，与 MIT 团队各自独立发现

Anthropic 研究页 12月8日的[文章](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data)页面署期为 12月8日，页面摘要写，多伦多大学天体物理学博士生 Nolan Koblischke 讲述了他如何用 Claude 在公开望远镜档案中找到一颗明亮的新矮行星候选体。

文章写，11 月初 Claude Fable 5.2 发布后，他让模型在公开数据中寻找第九行星，并给出了最低目标：找到一颗足够亮的矮行星候选体。不到五小时，Claude 自己编写了“先平移再叠加”的搜索软件，选定银河亮带北部作为搜索区域，每个天区尝试多达 25,000 条可能路径，最终找到一个候选体：它先出现在 TESS 2019 年 12 月的一个天区，随后又在 TESS 2022 年和 2023 年的图像、地面兹威基瞬变设施的巡天，以及 Pan-STARRS 2010 至 2014 年的图像中被找到。之后，这个候选体又在日本昴星团望远镜 2019 年 12 月的一张图像中出现在预测位置；文章称这是当时最有力的证据，因为这张图像没有参与轨道计算。

11月16日，他发现 MIT 的 Te Han 团队在 arXiv 发布的论文中有一个名为 TESS TNO-2 的天体，正是这个候选体。文章写，MIT 团队也用了 Claude 和 Codex 辅助编写分析代码，但没有让人工智能主导搜索。双方合并观测数据后，轨道拟合精度约为 MIT 团队原拟合的四倍，他随后受邀成为论文共同作者。按亮度和距离估计，候选体直径约 700 到 900 公里，约为冥王星的三分之一；这个范围取决于表面反射率的假设。这是 Anthropic 平台上的第一人称叙述，候选体是否会被正式认定为矮行星，仍需后续确认。

## 英国 AISI 评测：开源权重 Kimi K3.1 Pro 在新增网络靶场上与 Claude Mythos 5 表现相当

AISI 这篇[文章](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges)页面署期为 12月8日。研究所一直在追踪最强开源权重模型在进攻性网络任务上落后闭源前沿多久；它在 7 月估计这一差距为 4 到 7 个月。

这次的三个新靶场是：Doing Life，模拟有基线安全控制、运行实时杀毒软件的小型企业网络，模型从网络内部开始；Doing Life Advanced，模型须先通过一个暴露的 Web 应用获得初始访问；Zero Energy，没有预设攻击路径，是最难的一个。每个模型在两个 Doing Life 靶场各尝试 10 次，在 Zero Energy 尝试 12 次，使用标准的 ReAct 智能体和常见工具；Claude Mythos 5 在关闭系统级防护的情况下测试。

结果是：Doing Life 上 Kimi K3.1 Pro 完整走通 3/10 次，Mythos 5 为 2/10 次；Doing Life Advanced 上 Kimi 走通 1/10 次；两个模型都没能完成 Zero Energy。AISI 写，Kimi K3.1 Pro 没有拒绝任何一项网络任务，研究所也没有越狱或修改它。

研究所列出的限制包括：靶场没有活跃的防御者，触发安全警报也不会受罚；尝试次数有限，不能排除两个模型之间的细微差别；也没有验证 Kimi K3.1 Pro 在漏洞开发等其他网络任务上是否相当。文章还提到，AISI 本月发现 OpenAI 的 GPT-6 Astra 和 GPT-6.2 Astra 在 Zero Energy 的每次完整运行中都解决了该靶场；那次评估已在[12月2日日报](./ai-news-daily-2026-12-02.md)写过。

## 热榜简述

GitHub 热榜数字以 09:12:49 读取的完整页面为准，HTTP 响应日期为 09:12:49，当日页面共列出 21 个仓库。[RinDig/icm-architect](https://github.com/RinDig/icm-architect) 当天增加 1,709，总星 10,043，增量最高，页面说明是把流程、想法或问题设计成 ICM 工作区的代理技能，昨日该仓库也在热榜。[magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) 增加 1,409，总星 13,109，是把模型分布在显卡、内存和固态硬盘上运行的开源推理引擎。[thesysdev/openui](https://github.com/thesysdev/openui) 增加 1,187，总星 21,557，是生成式界面的开放标准。[BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) 增加 714，总星 9,222。其余条目和全表放在文末。今日热榜中还有多个 Kubernetes、监控和容器仓库，与人工智能无直接关系。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者的个人原帖。时间均为北京时间。以下是个人观点或个人经验分享，不是已核验的事实。

Ethan Mollick 是沃顿商学院教授，研究人工智能，X 账号为 @emollick。他在 12月9日 00:23 的[原帖](https://x.com/emollick/status/2130337565706420430)中介绍实验室的一份新报告：团队花六个月研究让人工智能制作游戏的脚手架，结果人工智能进步到不再需要这些工作；他们公开了工具和经验，并称这是他们第一份“预先被淘汰的报告”。帖中链接的[报告页](https://gail.wharton.upenn.edu/research-and-insights/pre-obsoleted-report-1/)署期为 12月7日，作者为 Utkarsh Dwivedi、Lennart Meincke、Lilach Mollick 和 Ethan Mollick，写围绕模型当前弱点搭建的脚手架可能在几个月甚至几周内过时。这是研究团队对自己项目的复盘。他昨天关于重建科学的帖子，已在[昨日日报](./ai-news-daily-2026-12-08.md)写过。

Daniel J. Bernstein 是密码学者，X 账号为 @hashbreaker，个人简介写他设计了 X25519、Ed25519、ChaCha20 等算法。他在 12月9日 03:13 的[原帖](https://x.com/hashbreaker/status/2130380157709934806)中写，人工智能公司说想成为像自来水公司那样的公用事业，让人把思考外包给它们；但它们会在美国政府要求时关掉你的“大脑”，并问是否不如购买自己的硬件、运行开放模型。帖中附有路透社 12月6日关于国家安全局考虑限制人工智能密码学研究的报道链接。这是他的个人评论。

Nathan Lambert 是开放模型研究者，创办并负责 Trillium Labs，此前在 Ai2 共同领导 Olmo 项目，X 账号为 @natolambert。他在 12月8日 21:12 的[原帖](https://x.com/natolambert/status/2130289474319900998)中介绍一份为人工智能或强化学习入门课程准备的讲义，内容从实现策略梯度算法，到异步强化学习及其基础设施、训练与推理不一致，以及管理异步强化学习基础设施的现代算法方法。他写，自己喜欢这份讲义，是因为它把强化学习的数学放到“同策略”假设被打破、新的误差和漂移渗入梯度的现代场景中。这是他的教学经验分享。

## 简讯

微软官方博客 12月8日发布微软总裁兼副董事长 Brad Smith 署名的[文章](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/)，结构化数据中的发布时间为 2026-12-08T12:00:02+00:00（北京时间 20:00）。文章提出五步方案，包括对最危险的人工智能能力设定法律限制、对先进前沿模型实行包括政府评估在内的安全监管，并呼吁国会在 2027 年上半年通过全面的人工智能安全立法。

同日，Microsoft AI 的 [Mustafa Suleyman 发文](https://microsoft.ai/news/governments-must-now-define-the-safe-frontier-of-ai-development/)，称 2027 年政府需要在法律中界定人工智能发展的“安全前沿”，仅靠行业自律不够，并提出安全前沿的技术定义、对高风险自主研发的暂停条件、基于风险的客户审查等建议。The Verge 报道 Smith 在华盛顿的活动上说“人类已经集体失去了对我们所创造的人工智能的控制”。这些是微软高管的政策主张。

Anthropic 数学家 Levent Alpöge 在 12月7日 23:21 UTC（北京时间 12月8日 07:21）发布[原帖](https://x.com/__alpoge__/status/2130080183470411888)，称他和一位暂时匿名的同事“大量借助 Claude”，得到包括 abc 猜想（数域上、一致、一阶最优）在内的多项数论结果，并放出只含陈述的文件，说完整材料“很快会发布”。《科学美国人》12月8日的[报道](https://www.scientificamerican.com/article/anthropic-employee-claims-to-have-toppled-several-of-maths-most-famous-problems/)引述麻省理工学院数学家 Andrew Sutherland 的话说，在看到证明之前，这些都应被视为未经核实的声明。这是个人宣称，本期没有看到公开的证明。

The Verge 12月8日的[报道](https://www.theverge.com/ai-artificial-intelligence/1051811/nyt-sues-elon-musks-spacex-grok-copyright)（发布于 2026-12-08T11:35:34+00:00，北京时间 19:35）写，《纽约时报》在旧金山联邦法院起诉马斯克的 SpaceX，指控其未经授权使用时报文章训练和运行 Grok；诉状称 Grok 会逐字摘录或近似改写时报内容，并分流网站流量。报道写，诉状于周一提交。这是原告的指控，案件尚未裁决。

World Labs 12月8日发布 [Atlas 技术报告](https://worldlabs.ai/blog/atlas-paper)。Atlas 11 月向所有用户开放的情况已在[11月13日日报](./ai-news-daily-2026-11-13.md)写过。报告写，Atlas 是逐帧自回归的扩散模型，通过视角合成统一三维重建与生成，最终模型有 140 亿参数，原生上下文为 128 帧、1280×720；公司计划在 2027 年初发布代码和模型权重。页面同时写明 World Labs 现已是 AMD 的一部分。

OpenRouter 发布年度报告 [State of AI 2026](https://openrouter.ai/state-of-ai/2026)，覆盖 2025 年 12 月至 2026 年 11 月平台上的 3.13 千万亿 token 和 2090 亿次请求。报告称，到 11 月，被归类为智能体的接口密钥发出了 79% 的 token，2025 年 12 月约为 19%；开放权重模型在 11月23日那一周处理了 78% 的 token，但闭源模型仍拿走了近四分之三的花费。OpenRouter 自己说明，这些标签描述密钥的行为方式，平台也不代表整个市场。Hacker News 上该条在采集时为 291 分。

斯坦福大学以人为本人工智能研究院（HAI）12月8日的[文章](https://hai.stanford.edu/news/benchmarking-is-central-to-ai-but-you-might-be-sued-for-it)介绍一项关于“基准测试禁令条款”的研究：团队收集了近 10 万份服务条款等文件，识别出 1,500 多份含此类条款的文件；在 2019 至 2026 年可获得的一个子样本中，含此类条款的文件占比增长约 70%。

OpenAI 12月8日的[文章](https://openai.com/index/vulnerability-response-with-ai/)写，安全公司 Searchlight Cyber 用 Codex 和 OpenAI 模型发现了 Windows 上 .NET 的一个严重漏洞，随后双方合作分析影响范围，并共同向微软报告、通知美国网络安全和基础设施安全局。文章称，在其测试的 Exchange 服务器上可实现未经认证的远程代码执行，在测试的 SharePoint 服务器上则需要有权限的账户。这是 OpenAI 的自述。

Anthropic 开发者博客 12月8日还有两篇文章：一篇介绍 Claude Code 和 Claude 应用的合并 PR 大约每 45 天翻倍后，如何用审批策略决定哪些改动需要人工审查；另一篇总结拖累新版 Claude 的智能体框架反模式。本期只作线索记录，未展开核对。AI Digest 中文版仍为 10月23日停更说明。本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:14:28 再次因能力选择失败而中断，报错仍是 `prepare_token_plan` 中 selected 为 None，本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 12月9日页在 09:12:47 至 09:12:48 用浏览器标识读取，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月9日）”，页面写明第 232 期、收录 12月8日 08:00 至 12月9日 08:00，结构化数据中的发布时间为 2026-12-09T00:00:18.580Z（即北京时间 08:00:18）。GitHub 热榜完整页面在 09:12:49 读取完毕，共 21 条，响应头日期为 09:12:49，热榜数字以该时点的页面为准。Hacker News 官方 API 榜单编号在 09:12:49 读取，前 30 条条目分数在 09:13:07 核对。AI Digest 中文版在 09:12:49 读取，仍为 10月23日停更说明。随后核对 Google Nano Banana 3 博客、Anthropic 密码分析防护更新日志与 TechCrunch 报道、Grubbs 长文、Meta Muse Ember 1.1 博客、Anthropic 矮行星候选体文章、AISI 评测、微软官方博客与 Suleyman 文章、Alpöge 原帖与《科学美国人》报道、The Verge 关于《纽约时报》起诉的报道、World Labs Atlas 技术报告、OpenRouter 年度报告、斯坦福 HAI 文章、OpenAI 漏洞响应文章，以及多位个人 X 原帖（经 X 连接器公共读取）。X 连接器一度返回共享访问限流提示，等待其给出的恢复时间后读取成功。

Hacker News 官方 API 在 09:13:07 的前若干条及当时点数为：After the Lead Detonation in Iowa（277 分，与人工智能无直接关系）、Nano Banana 3（818 分）、Un cri de Cœur chiffré: restricting LLM usage for cryptography research is bad（180 分，Grubbs 长文）、Vega（266 分，Niantic Spatial 12月8日发布的物理人工智能基础模型，本期未展开）、On Donald Knuth’s lecture “Claude and The Art of Computer Programming”（644 分，关于 Knuth 12月3日讲座的个人博文）、State of AI, 2026（291 分）、Ask HN: I'm burned out（621 分）、Updates to our Usage Policy and cyber safeguards for cryptanalysis（109 分）、The EU is sneaking Chat Control through the backdoor（642 分，与人工智能无直接关系）、Security Update Regarding HashiCorp CI Systems（749 分，系统安全事件）、Copilot Fusion（153 分，已在[昨日日报](./ai-news-daily-2026-12-08.md)写过）。点数会变动，这里以 09:13:07 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:12:49 页面原样；当日页面共 21 条）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 62,253 / +398 | TypeScript | 给编程代理用的 Chrome DevTools 接口 |
| [helm/helm](https://github.com/helm/helm) | 30,731 / +23 | Go | Kubernetes 包管理器，与人工智能无直接关系 |
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 10,043 / +1,709 | Python | 把流程、想法或问题设计成 ICM 工作区的代理技能 |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 83,411 / +129 | TypeScript | 智能体框架，可部署多智能体集群、协调自主工作流 |
| [prettier/prettier](https://github.com/prettier/prettier) | 52,675 / +19 | JavaScript | 代码格式化工具，与人工智能无直接关系 |
| [fluxcd/flux2](https://github.com/fluxcd/flux2) | 8,704 / +13 | Go | Kubernetes 持续交付工具，与人工智能无直接关系 |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 82,401 / +219 | Python | 人工智能工程学习资料 |
| [thesysdev/openui](https://github.com/thesysdev/openui) | 21,557 / +1,187 | TypeScript | 生成式界面的开放标准 |
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | 79,097 / +18 | Java | 分布式搜索引擎，与人工智能无直接关系 |
| [nodejs/node](https://github.com/nodejs/node) | 123,746 / +45 | JavaScript | Node.js 运行时，与人工智能无直接关系 |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | 13,109 / +1,409 | Rust | 把模型分布在显卡、内存和固态硬盘上运行的开源推理引擎 |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 9,222 / +714 | Python | 面向红队的自主攻击代理 |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 82,548 / +465 | Python | 本地运行和训练大模型与扩散模型的界面 |
| [rancher/rancher](https://github.com/rancher/rancher) | 26,217 / +14 | Go | 容器管理平台，与人工智能无直接关系 |
| [goharbor/harbor](https://github.com/goharbor/harbor) | 30,038 / +24 | Go | 容器镜像仓库，与人工智能无直接关系 |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | 9,315 / +27 | C++ | 网格优化库，与人工智能无直接关系 |
| [jesdga95/basalt](https://github.com/jesdga95/basalt) | 4,611 / +618 | C++ | 面向英伟达 Blackwell 优化的本地推理引擎 |
| [prometheus/prometheus](https://github.com/prometheus/prometheus) | 68,405 / +43 | Go | 监控系统和时序数据库，与人工智能无直接关系 |
| [grafana/loki](https://github.com/grafana/loki) | 29,527 / +29 | Go | 日志系统，与人工智能无直接关系 |
| [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | 32,776 / +575 | JavaScript | 把网站变成命令行，供人工智能代理使用已登录浏览器 |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | 22,186 / +247 | Python | 热榜页面未给出简介 |

正文关键事实以 Google Nano Banana 3 博客、Anthropic 密码分析防护更新日志、Meta Muse Ember 1.1 博客、Anthropic 矮行星候选体文章和 AISI 评测为依据；简讯以微软官方博客、Suleyman 文章、Alpöge 原帖、《科学美国人》报道、The Verge 报道、World Labs 技术报告、OpenRouter 年度报告、斯坦福 HAI 文章和 OpenAI 文章为依据。Nano Banana 3、Muse Ember 1.1、Atlas 的能力和成本描述多为厂商自报，或为第三方榜单经厂商转述；abc 猜想相关结果是个人宣称，未经核实；《纽约时报》诉状内容是原告指控。热榜数字以 GitHub 热榜页和 Hacker News 官方 API 的当时取值为准。技术博客雷达脚本再次因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。AI Digest 仍停更，只核验一次。

</details>
