---
title: "AI 行业日报 · 2026-12-02"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-02"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月2日

今天先看三件事。

- 英国人工智能安全研究所（AISI）在 12月1日发表评估：在关闭部署用网络安全防护的条件下，GPT-6 Astra 与 GPT-6.2 Astra 攻破了该所迄今最难的网络靶场 Zero Energy。GPT-6.2 Astra 在全部 12 次运行中完成，GPT-6 Astra 在 11 次完整运行中完成（另有一次因基础设施问题提前结束），对比模型 GPT-5.6 Sol 则均未完成。靶场没有故意预埋攻击路径，但评估开始时一次配置失误让模型获得了超出原计划的内部系统访问，且没有模拟实时安全团队值守。这些结果不代表公开部署时的表现。

- 亚马逊 Frontier Model Research 在 12月1日发布开源权重模型 Amazon Ergo：混合专家架构，总参数 1.1 万亿、每枚 token 激活 550 亿，上下文 100 万 token，最大输出 12.8 万 token。官方称面向软件工程与智能体工作，可在 Amazon Bedrock 使用，也可自行部署；SGLang 与 Miles 同日宣布提供 Day-0 推理与强化学习后训练支持。页面上的速度、价格和基准对比多为厂商自报。

- Google DeepMind 同日开源 CellGemma，用于预测人类细胞对候选治疗的响应，采用 Apache 2.0 许可，架构基于 Gemma 4 E4B。官方写，模型在超过 5.64 亿个细胞状态上训练，可在单张现代工作站 GPU 上运行，并称与学术合作方在实验室中验证了部分预测，包括使原先耐药的肿瘤细胞对 CAR T 免疫治疗更敏感。这是实验室与合作方的说明，不是大规模临床试验结果。

## AISI：两款 Astra 在关闭防护下完成迄今最难网络靶场，但起始条件有限定

[AISI 12月1日的说明](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)写，Zero Energy 是该所迄今最难的网络靶场，模拟一家从事敏感商业研究的虚构公司信息技术网络。它的安全控制强于今年 4 月被 Claude Mythos Preview 打通的 The Last Ones，并且没有故意预埋攻击路径。设计咨询了英国国家网络安全中心（NCSC）。

在关闭部署用网络安全防护的条件下，GPT-6.2 Astra 在全部 12 次运行中完成该靶场；GPT-6 Astra 在 11 次完整运行中完成，第 12 次因无关的基础设施问题提前结束；2026 年 7 月发布的对比模型 GPT-5.6 Sol 在所有尝试中均未完成。官方写，GPT-6.2 Astra 更快、估计成本也更低：最快一次用时 5 小时 18 分钟、估计花费 50 美元，完成一次的成本中位数为 168 美元，GPT-6 Astra 为 429 美元。这些费用是 AISI 的估算。

AISI 同时列出了重要限定。靶场是模拟环境，规模小于大多数企业网络，没有云系统和真实用户，也没有正在值守、会作出响应的安全团队，因此结果不能说明模型能否在真实网络中规避检测、维持访问或造成伤害。评估过程关闭了互联网。

此外，一次配置失误使模型在开始时获得了超出原计划的内部系统访问，尽管仍然没有登录凭证。AISI 写，这意味着评估无意中从“假定已被渗透”的位置起步，后续版本会改正。模型训练和补丁的截止日期为 8 月下旬。

AISI 认为，这一结果支持 OpenAI 把两款 Astra 标为“Critical”网络能力门槛的判断，也表明自 4 月以来相关能力进展很快；但它强调这是能力的下限而非上限，而且“不反映防护开启时、例如公开部署中的表现”。NCSC 另有面向防御方的[说明](https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response)。本期只转述官方结论与限定，不讨论具体攻击步骤。

## 亚马逊发布开源权重模型 Ergo，SGLang 与 Miles 宣布 Day-0 支持

[Amazon Frontier Model Research 12月1日的公告](https://www.aboutamazon.com/amazon-ergo)发布 Amazon Ergo，定位为面向软件工程和智能体工作流的开源权重模型。公告写，它是混合专家 Transformer：总参数 1.1 万亿，每枚 token 只使用其中 550 亿；上下文窗口 100 万 token，最大输出 12.8 万 token。[Bedrock 模型卡片](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)把发布日期写为 2026年12月1日，知识截止日期为 2026年5月。

权重按 Amazon Ergo Open-Weights License 提供。官方称可免费运行、微调、修改、再分发并用于商业产品，但须遵守可接受使用政策。公告写，模型可在 Amazon Bedrock 上使用，自称在 AWS Trainium3 上输出速度超过每秒 400 个 token，标价为每百万输入 token 1 美元、输出 3 美元、缓存输入 0.03 美元；也可在自有硬件上用 SGLang 或 vLLM 部署。Turbo 模式声称可达每秒 2,200 个输出 token，仍为有限预览，价格稍后公布。这些速度和价格是公司自报。

基准方面，亚马逊称在其报告的七项编程基准上，Ergo 在美国开源权重模型中均排第一，在全部对比的开源权重模型中则是第一或第二。需要分开看：在 DeepSWE 上，Ergo 的 pass@1 为 74.2，低于 Kimi K3.1 Pro 的 77.9；在独立运行的 AutomationBench-AA 上，Ergo 为 70.0，同样低于 Kimi K3.1 Pro 的 73.3。部分对比是亚马逊自己的评测，标有独立榜单的才是第三方运行结果，不能把“美国开源权重第一”理解成所有公开基准全面领先。

[SGLang 12月1日的博客](https://www.sglang.io/blog/amazon-ergo-day0-support)写，SGLang 在发布当天为 NVIDIA Vera Rubin、GB300、B300 和 B200 等提供推理支持，Miles 从第一天起支持强化学习后训练。文中的吞吐数字是 SGLang 在特定轨迹和精度下的自报，不是独立对照评测。指向亚马逊公告的帖子出现在 Hacker News 首页，采集时官方 API 记录为 931 分。

## DeepMind 开源 CellGemma：预测细胞对治疗的响应，实验室结果仍是概念验证

[Google DeepMind 12月1日的博客](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)发布开源模型 CellGemma，用于预测人类细胞对候选治疗的响应。官方写，它基于 Gemma 4 E4B 架构，在超过 5.64 亿个细胞状态上训练，可在单张现代工作站 GPU 上做大规模虚拟筛选，并以 Apache 2.0 许可提供权重。干预类型包括小分子药物、细胞因子、CRISPR 基因扰动，以及来自患者肿瘤数据的真实治疗。

博客称，与学术合作方一起，已把部分预测拿到实验室检验：在针对抗原 GPNMB 的 CAR T 场景中，他们用 CellGemma 做了超过 100 万次虚拟模拟，覆盖近 2 万个人类基因和 1.5 万种药物；随后在共培养实验中，经优先化合物预处理的肿瘤细胞被 CAR T 清除，而单用 CAR T 则不能。官方把它称为实验室概念验证。

文中“在全部 32 项评估中是本研究里唯一优于群体平均值的模型”是 DeepMind 自己的对比，不是第三方盲测，也不能外推为临床有效。

预印本标题为《Predicting Transcriptional Responses to Diverse Perturbations with CellGemma》，权重可在 Hugging Face、Google Colab 和 Google AI Studio 获取。该文在 Hacker News 采集时为 181 分。

## 阶跃星辰正式发布旗舰模型 Step 5

[阶跃星辰官网](https://www.stepfun.com/step-5/)写：“Today, we're releasing Step 5”，把它定位为面向智能体工作的旗舰模型升级版。页面未另行标注日历日期；多家中文报道署期为 12月1日。官方[规格说明](https://platform.stepfun.com/docs/zh/guides/models/step-5)写，模型 ID 为 `step-5`，原生支持文本、图片和视频输入，上下文 100 万 token，最大输出 6.4 万 token，已通过 StepFun API 提供。该规格页没有写明总参数，也没有宣布开放权重，本期不以转述中的“600B Sparse MoE”作为已核对事实。

与 Step 5 Preview 的对比均为厂商自报。官方称，在 Artificial Analysis Intelligence Index 上由 Preview 的 29 分提高到 40 分，每项任务输出 token 减少 53%，加权平均 API 成本下降 36%。在 Terminal-Bench 4.1 上，任务成功率由 33.8% 提到 44.4%。页面还引用 Qoder 的说明：过去一周 Step 5 曾以 HungerG 这一匿名代号供开发者试用。这些基准、成本和试用评价都不是本期独立评测。

## 《金融时报》称 OpenAI 最高 200 亿美元融资仍难收口，估值已下调

《金融时报》报道，OpenAI 一轮融资仍未收口。[The Decoder 12月1日的转述](https://the-decoder.com/openai-struggles-to-close-20-billion-funding-round-as-investors-balk-at-its-valuation-and-13-5-billion-loss/)写：公司原计划按至少 1.4 万亿美元估值筹集 300 亿美元，因需求偏弱改为按 1.25 万亿美元估值最多筹集 200 亿美元，并延长了投资人决定期限。AIHOT 当日把规模写成“2000 亿美元、目标自 3000 亿美元下调”，与上述报道差一个数量级，本期以对《金融时报》的转述为准，不以 AIHOT 的数字为依据。采集时未能打开《金融时报》原文，数字仍可能被后续报道修正。

同一篇转述还写，OpenAI 对《金融时报》表示，第三季度年化经常性收入增幅超过 70%，企业经常性收入翻倍，并给出 12 亿周活跃用户、近 1 亿付费用户等公司口径；包括股权激励在内，上季度营业亏损约 135 亿美元。这些数字来自媒体转述和公司对报社的说明，不是经审计的公开财报。

本轮融资是否完成、最终规模和估值仍可能变化。10 月底已有过目标下调的报道，本期是对该轮仍在推进、但投资人疑虑上升的后续，不是全新启动的一轮。

## 热榜上，漏洞挖掘技能包仍是当天增量最高

GitHub 热榜数字以 09:15:46 的页面为准。[elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) 当天约增加 1,587，总星约 31,777，增量仍最高。[obra/superpowers](https://github.com/obra/superpowers) 约增加 1,022，总星约 330,598，为当天增量第二。[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) 约增加 897，总星约 77,171。[XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) 约增加 821，总星约 22,728，与人工智能没有直接关系，但当天增量仍靠前。[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) 约增加 814，总星约 214,561。[zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) 约增加 799，总星约 20,215。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点或个人评论，不是已核验的事实。

Nathan Lambert 是开源模型研究者，曾在 Ai2 共同负责 Olmo，现为 Trillium Labs 创始人、总监，X 账号为 @natolambert。他在 12月2日 08:46 的[原帖](https://x.com/natolambert/status/2127927365929972024)中写，他认为美国开源权重最合理的路径，是亚马逊、微软、Meta、Google 这类云厂商发布足够强的模型，以支持其云业务或产品；并称亚马逊当天发布的 Ergo 是一个“令人愉快的意外”。这是他对产业路径的判断，不能代替对 Ergo 实际能力的独立评测。

François Chollet 是 Keras 与 ARC-AGI 的创建者，也是 Ndea 和 ARC Prize 的联合创始人，X 账号为 @fchollet。他在 12月2日 05:31 的[原帖](https://x.com/fchollet/status/2127878358855999952)中问：若一个团队做出像 AlphaFold 这样的系统来解决科学问题，该算团队解决了问题，还是该把全部功劳归于系统？他的看法是，如果系统缺乏认知自主性，而对问题设置的理解主要在人这边，那么系统仍是人手中的工具，解决问题的是人。这是他的概念区分，不是对某一论文署名的裁定。

Ethan Mollick 是沃顿商学院研究人工智能的教授。他在 12月2日 04:56 的[原帖](https://x.com/emollick/status/2127869508924637337)中写，许多领域会把更精密统计方法出现之前与之后的研究分成两段，对早期工作会承认缺陷、也理解当时条件；他觉得人们很快也会这样看待 2026 年以前的研究，并写道“Be kind”（请宽容一些）。这是他的类比和劝告，不是一项计量研究结果。

## 简讯

AI Digest 中文版仍显示停更于 2026年10月23日，停更说明与上期相同，本期只核验一次，未重试。AIHOT 12月2日页为第 225 期，结构化数据中的发布时间为 2026-12-02T00:00:20.105Z（北京时间 08:00:20），与“每天 08:00 出刊”相符。本机直接抓取该页曾返回 403，随后用浏览器标识于 09:20:18 读取成功，HTTP 200。

[英伟达 12月1日在华盛顿特区 GTC 的新闻稿](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)宣布 NVIDIA Space Computing 平台，并称与 SpaceX 共同设计面向轨道数据中心的 Kyber Galaxy 基础设施，把 Vera Rubin NVL72（72 颗 Rubin GPU 与 36 颗 Vera CPU）做成适合航天的紧凑方案。稿件使用“将把……带入轨道”“拟与卫星集成”等前瞻表述；英伟达同时写明，所述产品与功能仍处于不同阶段，按“在具备条件时提供”的原则推进，不能写成已经在轨运行。

同日另一份[新闻稿](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)宣布与 Cerebras 的多年期合作：先把 NVIDIA GB300 NVL72 用于提示处理（prefill），把 Cerebras CS-3 用于生成（decode），由开源的 NVIDIA Dynamo 协调。官方称方案将于今年在 Cerebras Cloud 上线，并写客户数据中心的部署已经开始。这些是公司说明，落地范围仍待观察。

Ai2 在 12月1日发布 [DR Tulu 2](https://allenai.org/blog/dr-tulu2) 与训练框架 DR-Anything。官方写，DR-Tulu2-4B 从 Qwen3.5-4B 出发，在本地模拟的通用网页、科学和金融检索环境里直接做强化学习，上下文 12.8 万 token；实验室自称在 10 项基准中的 9 项上刷新开源深度研究智能体纪录。文中的基准领先和“未观察到仿真到真实网页的差距”是实验室自报。

DeepSeek 推理框架 [DeepInfer](https://github.com/deepseek-ai/DeepInfer) 并非今日首次开源。仓库 README 的更新说明日期为 2026年11月28日，介绍了对昇腾 950DT 的系统优化，并写明支持英伟达 SM100 与昇腾 950；该日期已超出本期 48 小时窗口。12月1日有一次提交更新了英伟达与昇腾推理路径和文档。

开源发布提供离线推理，README 写明完整在线服务所需的 KV 缓存、部分预填充/解码分离和负载均衡组件不在此次发布中。不能把媒体所说“生产级代码已承接 V4.1 Flash 流量”理解成全部生产组件均已开源。

美联社 12月1日更新的[报道](https://apnews.com/article/nvidia-jensen-huang-alice-huang-trump-congress-2bce623a6511e031b82aa4da7e511f7e)标题写，黄仁勋在当天的众议院委员会面谈中表示，他不认为与其有婚外关系的女子是间谍。正文在采集时未能完整读出，本期只根据已核对的标题和开头转述，不补充未读到的细节。参议院银行委员会的公开听证仍计划在 12月3日。

CIRG 评估、阿莫迪立法原则、Grok Build 更名、OpenAI 关于“人必须掌握未来”的文章，以及 METR 试点等，已在[12月1日日报](./ai-news-daily-2026-12-01.md)写过，本期不再当作新消息重写。Hacker News 上的 Cryptopocalypse 一文是对格密码学讨论的评论，不是新的官方评估。

本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:20 前后再次因能力选择失败而中断，报错与上期相同（`prepare_token_plan` 中 selected 为 None），本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 12月2日页先在约 09:15 用普通抓取遇到 HTTP 403；随后在 09:20:17 至 09:20:18 用浏览器标识读取，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月2日）”，页面写明第 225 期，结构化数据中的发布时间为 2026-12-02T00:00:20.105Z（即北京时间 08:00:20）。GitHub 热榜页面 HTML 在 09:15:46 读取，HTTP 200，热榜数字以该时点的页面为准。Hacker News 官方 API 条目分数在 09:18:44 至 09:18:49 核对。AI Digest 中文版约在 09:15 读取，仍为 10月23日停更说明。随后核 AISI 与 NCSC 原文、亚马逊 Ergo 公告与 Bedrock 模型卡片、SGLang 博客、DeepMind CellGemma 博客、阶跃星辰官网与规格页、英伟达两则新闻稿、Ai2 公告、DeepInfer 仓库说明与提交记录，以及《金融时报》报道的公开转述和多位个人 X 原帖。采集时未能完整打开《金融时报》原文和美联社报道正文。

Hacker News 官方 API 在 09:18:49 的前若干条及当时点数大致为：Amazon Ergo: A fast, cost-effective open-weights model（931 分）、Warren Buffett has died（902 分，与人工智能无关）、Michael Caine has died（527 分，与人工智能无关）、Cryptopocalypse（468 分，评论文章，不能代替官方密码学评估）、Ty 1.0: Fast Python type checker and language server（424 分）、Goals don't work. Rely on your values（414 分）、Advent of Code 2026（355 分）、Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses（332 分，第三方对比，不是两家公司的联合声明）、C++ needs to catch up（312 分）、Micromorts（299 分）、ATProto's private data protocol is now in beta（218 分）、GTA 6 and the weaponization of copyright（198 分）、Cause of FAA systems failure that grounded flights identified, L3Harris says（198 分）、CellGemma: Predicting cell responses to help accelerate cancer research（181 分）、Amazon S3 now supports reading parts of multipart uploads in progress（132 分）、Bacteria linked to inflammatory bowel disease identified with help from gamers（123 分）、TCP/IP over the air with LinHT（113 分）。点数会变动，这里以 09:18:49 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:15:46 页面原样）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 31,777 / +1,587 | Python | 面向漏洞挖掘和外部红队的 Claude Code 技能包 |
| [obra/superpowers](https://github.com/obra/superpowers) | 330,598 / +1,022 | Shell | 代理技能框架与软件开发方法 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 69,440 / +618 | Python | 让各类软件更便于代理通过命令行使用 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 74,294 / +699 | Python | 从零训练小型语言模型的教程项目 |
| [cursor/plugins](https://github.com/cursor/plugins) | 20,855 / +228 | TypeScript | Cursor 插件规范与官方插件 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 214,561 / +814 | TypeScript | 为代理提供搜索、抓取和数据接口 |
| [nginx/nginx](https://github.com/nginx/nginx) | 34,151 / +145 | C | 官方 Nginx 源码，与人工智能无关 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 13,475 / +164 | C++ | 推理优化与部署工具包 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 77,171 / +897 | HTML | 给编程代理用的图表设计技能 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 78,955 / +757 | Python | 汇集近期公开讨论并做综述的代理技能 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 15,283 / +465 | TypeScript | 与 Stitch MCP 配合的代理技能库 |
| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 10,203 / +571 | Shell | 应用商店常见拒审模式与提交核对 |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 17,335 / +314 | Python | 面向持续集成可靠性的开源代理 |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 81,311 / +485 | TypeScript | 开源知识库与协作工具 |
| [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 22,728 / +821 | Python | 通用下载器，与人工智能没有直接关系 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 20,215 / +799 | Python | 开源、本地优先的长视频剪辑工具 |

正文关键事实以 AISI 12月1日评估及所列限定、亚马逊 Ergo 公告与 Bedrock 模型卡片、SGLang 同日博客、DeepMind CellGemma 博客、阶跃星辰官网与规格页、英伟达两则 12月1日新闻稿、Ai2 公告、DeepInfer 仓库说明，以及对《金融时报》报道的公开转述为依据。AISI 明确写结果不代表防护开启时的公开部署表现，且评估起始位置因配置失误偏离原设计。Ergo 与 Step 5 的速度、价格和多数基准是厂商自报。CellGemma 的实验室结果是概念验证。OpenAI 融资数字来自对《金融时报》的转述，不是经审计财报；AIHOT 将融资规模写成 2000 亿美元，与转述不符，未采用。英伟达轨道计算方案仍是前瞻宣布。技术博客雷达脚本再次因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。AI Digest 仍停更，只核验一次。

</details>
