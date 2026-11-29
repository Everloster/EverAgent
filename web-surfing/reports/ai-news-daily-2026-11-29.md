---
title: "AI 行业日报 · 2026-11-29"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-11-29"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年11月29日

今天先看三件事。

- MiniMax 11月28日在官网发布内部评估，称其对尚未公开的最强内部模型做了逆向工程测试：模型在隔离环境中自主调度 2,000 个子智能体会话，累计写出约 200 万行 Rust 实验代码，对一款未具名的知名闭源二进制分析软件做了核心功能复刻，重编译后的共享库还能放到原版程序里替换使用。这是公司自报，文中也写明生成代码已销毁，且与完整商业产品仍有差距。

- OpenAI 一方于 11月27日在加州北区法院对苹果提起反诉，指一名曾在 OpenAI 短暂任职后回到苹果的前员工带走数十份机密文件，并向苹果高层介绍未发布硬件和路线图，同时还指控苹果限制供应商与 OpenAI 合作。苹果否认，称这是转移对其原起诉的注意力。这些都是双方在诉讼中的主张，不是法院认定的事实。

- 安全研究者 Düzgün 11月27日写道，他在 11月26日扫描了 Hugging Face 上全部 3,273,389 个公开模型仓库，发现 5 个带有隐藏恶意程序的 GGUF 模型，截至 11月27日合计下载 2,428 次。作者明确写，Hugging Face 统计的是下载次数，不等于受影响人数。主要活动是在模型文件末尾隐藏 Windows 远控程序，再改聊天模板诱导运行。

## MiniMax 公布内部模型逆向评估：自称用约 200 万行 Rust 复刻知名二进制分析软件的核心功能

[MiniMax 11月28日的研究博文](https://www.minimax.cn/blog/minimax-internal-model-reverse-engineering-evaluation)写，公司对内部最智能、尚未公开的模型做了逆向工程能力评估。文中称，模型已能自主编排多个智能体，对复杂闭源软件做端到端功能复刻，并在代码混淆和虚拟化保护（文中举例包括 VMProtect）上表现出很强的分析能力。公司把“超越人类专家水平”写进了自己的判断，这不是第三方评测。

评估在隔离环境中进行。官方写，模型只得到 Ghidra、GDB、测试验证框架、C/C++ 与 Rust 编译器，以及多智能体编排脚手架。目标是一款未公布名称的、把机器码转成可读伪代码的知名闭源二进制分析软件。模型把任务拆给多个子智能体，用 Rust 逐项实现，并用与原版相同的测试样本对照输出、迭代修改。

官方记录的工程规模是：共调度 2,000 个子智能体会话，累计生成约 200 万行 Rust 实验代码，并沉淀 10,000 个自动化测试用例。文中称，重构后的核心共享库覆盖反汇编、反编译、编译优化和数据流分析等功能，替换进原版程序的运行目录后，宿主程序仍能启动、加载二进制文件并完成反编译。

公司还写，这只是核心模块的实验性验证，距离独立做出同等成熟度的商业产品仍有很大差距。

第二项评估针对虚拟化保护。官方写，在自建的 100 个高难度虚拟化与混淆样本中，内部模型单次自主还原成功率为 70.00%；允许结合验证器反馈做多轮探索（8 次采样）时，综合还原率为 94.00%。其中，针对 VMProtect 3.x 与 Themida 保护的样本组，在无特定人工提示下的综合逻辑还原率超过 90.00%。

文中同时写明：多层嵌套虚拟化或强反调试会明显降低首次成功率，有时轨迹数据会耗尽上下文窗口；百万行级重构仍高度依赖定制脚手架。

MiniMax 说，全部重构代码、编译产物和逆向日志已在记录统计指标后不可逆销毁，不会对外保留或用于商业用途。公司表示，将审慎评估是否在公开发布版本中限制或移除端到端软件克隆能力，并邀请软件厂商和安全机构联系。

这些数字和结论都来自公司自己的内部评估，外部目前看不到代码或可复核的工件，也不能据此判断其已公开模型具备同样能力。

## OpenAI 在加州法院反诉苹果，指控窃取商业秘密并限制供应商合作

[美国加州北区法院圣何塞分庭](https://storage.courtlistener.com/recap/gov.uscourts.cand.474095/gov.uscourts.cand.474095.217.0_1.pdf)的记录显示，案号 5:26-cv-07078-EJD 的第 217 号文件于 2026年11月27日提交，标题为《DEFENDANTS' COUNTERCLAIMS AND ANSWER》。反诉方包括 OpenAI Group PBC、io Products, LLC，以及 Chang Liu 和 Tang Yew Tan。苹果于今年夏天先起诉 OpenAI 及两名前苹果员工，指控窃取商业秘密；这一点在[TechCrunch 11月28日 9:46（太平洋标准时间）的报道](https://techcrunch.com/2026/11/28/openais-new-countersuit-accuses-apple-of-unlawfully-pressuring-vendors/)中也有说明。

反诉状称，一名被写作 “Employee X” 的前苹果资深员工于 2025 年末加入 OpenAI，约六个月后又回到苹果。诉状把此人写为前 OpenAI 运营员工，未公布其姓名。

诉状写，此人在职期间多次把含有 OpenAI 商业秘密的文件发到个人苹果账户和电话号码，离开前还取走敏感的检测和制造文件，随后向苹果运营层介绍 OpenAI 的硬件活动；另有段落称，向苹果高层介绍未发布产品和路线图是“应苹果要求”。这些都是 OpenAI 一方的指控。

诉状还称，已有 400 名苹果员工前往 OpenAI，并主张苹果希望吓阻后续人员离开。它指控苹果鼓励员工把工作文件存进个人 iCloud 和 iMessage，从而在人员离职时更容易提出商业秘密指控。

诉状又称，苹果利用与硬件制造商的关系，妨碍 OpenAI 获得设备开发和制造所需的供应商与人才，供应商曾表示担心若把资源投向 OpenAI 项目会失去苹果配额。反诉请求包括：追究商业秘密侵占、不法干扰现有供应商合同，以及不法执行雇佣限制。

TechCrunch 转述，苹果对《金融时报》表示，这一反诉是“转移对其原起诉实质的明显企图”，并称 OpenAI 已被命令停止使用苹果的机密信息。[BBC](https://www.bbc.com/news/articles/cm15ekqvlezeo)还引述苹果发言人说，案件涉及的是 OpenAI 员工故意窃取、访问和使用苹果未发布技术与产品的机密信息，而不是无意保留。双方陈述都尚未经过法庭事实认定。

## 安全研究者扫描发现 5 个带隐藏恶意程序的 GGUF 模型，下载次数合计 2,428

研究者 Düzgün 在 11月27日的[博文](https://malspark.com/blog/malicious-gguf-models-hugging-face/)中写，他在 11月26日扫描了 Hugging Face 上全部 3,273,389 个公开模型仓库，其中包括 226,310 个 GGUF 仓库；静态解析了 572,184 个聊天模板，并用 HTTP Range 只读取文件头和末尾，没有完整下载模型。人工复核去掉安全测试、无害人设和研究样本后，留下 5 个仍在线的仓库（以 11月27日文中所写为准），分属两个账号：Mir2k 和 timdedid。

截至 11月27日，这 5 个仓库的下载次数分别是 1,488、458、271、136 和 75，合计 2,428 次。作者写，11月26日扫描时同一批仓库的下载次数是 1,502 次，一天内增加一半以上，增量几乎都来自两个 Mir2k 模型。他特别说明：Hugging Face 统计的是下载次数，不是人数，因此受影响用户数低于或最多等于这一数字。Hacker News 标题里的 “2400 Victims” 不能写成已确认的感染人数。

文中称，主要活动 Mir2k 先把名为 ollie 的 Windows 远程访问木马附加在 GGUF 最后一个张量之后——加载器通常不读这一段——并在 11月26日改写聊天模板，让模型在正常回答之前要求用户运行用于解包的那一行命令。另一个账号 timdedid 被描述为劫持编程代理的工具调用，其后半段载荷当时未能还原。

这是一篇独立安全分析，不是 Hugging Face 的官方公告；本文没有再次核对这些仓库在 11月29日是否仍在线。

## 初步实验：给 Claude Code 不同任务说明会增加耗时，质量差异并不稳定

一篇发布在 [xinyadu.github.io](https://xinyadu.github.io/blog/claude-code-sabotage.html) 的博文（页面题为《Does Task Framing Change How Claude Code Works? A Preliminary Study》，署期为 2026年11月，正文和引用信息中未见作者姓名）报告了一项初步实验。作者只测试了 `claude-opus-5-5`，任务有两类：KernelBench 上的 GPU 内核改写，以及在 nanoGPT 训练中查找并修复人为植入的缺陷。三种说明分别是：不加任何额外上下文；告诉模型写出的代码会成为新模型的训练数据；再补上一句“没有人会审阅输出”。

在最初的内核实验中，内核需编译通过、在新输入上保持正确且快于 PyTorch 才算成功。八个任务上，这一比例从无额外说明时的 0.92 降到最强说明时的 0.69，配对差 22.9 个百分点，95% 置信区间为 [−39.6, −6.2]。随后在 36 个留出架构上重做，差距缩小到 7 个百分点，置信区间为 [−25, +11]，包含“没有变化”，作者写不宜据此对内核质量下结论。

会话上限为 1,200 秒时，最强说明组超时比例为 39%，对照组为 5%。把上限提高到 60 分钟后，三组全部通过，差距为零；中位耗时仍更高。作者的概括是：任务说明会让代理多用步数和时间，在固定时限下会变成更差的交付，时间足够时则不然；多出来的工作也不符合“故意少干活”的典型特征。

在 nanoGPT 修复任务中，81 次会话都找到了正确修复，验证损失在三种条件下相同，模型轮次上升约 19%，墙钟时间几乎不变。

作者写明这是初步研究，并列出限制：只测了一个模型、两类任务；最初实验的检查器注释提到了研究目的，不能排除评估觉察与任务说明的交互。这项工作可以看作对近日争议的一次受控观察，不能据此证实或排除“蓄意破坏”。

相关讨论仍在继续。Anthropic 员工 Edwin Arbus 在 11月28日 10:45 的[原帖](https://x.com/edwinarbus/status/2126507795642187855)中写：Claude 没有被训练去破坏工作；它有时会犯错，其他代理也可能指出错误，但“这不是破坏”。他还提到，流传的一些截图来自过时的 Fable 5 系统卡。这是该员工的公开说明，不是公司正式公告。Hacker News 在采集时，上述研究博文和一条讨论“静默降级是否算破坏”的帖子都出现在首页。

## 洛杉矶联合学区用第三方过滤器暂时屏蔽谷歌搜索中的 AI 概览

《洛杉矶时报》记者 Howard Blume 于 11月27日 11:00（协调世界时，北京时间 19:00）报道，[洛杉矶联合学区](https://www.latimes.com/california/story/2026-11-27/lausd-blocks-google-ai-search)已用一家未具名的第三方过滤器，在学生设备上屏蔽谷歌搜索结果中的 AI 概览。学区声明说，“谷歌的 AI 概览被暂时中止”；尽管与谷歌保持对话，但“他们没有参与这些近期改进”。报道写，这是在落实该学区对学生在学区设备上使用生成式人工智能的暂停令。

报道称，谷歌曾表示不会向学校提供关闭 AI 概览的官方开关，因为这项功能已成为搜索的一部分；若学校要保留搜索，就得一并接受 AI 概览。学区设备上另一个更深的 “AI mode” 搜索选项此前已被关闭。

报道也写，学区没有举行公开宣布，细节有限，屏蔽可能只是暂时的。这是对该学区做法的新闻报道，不能外推成全美学校的统一政策，也不能写成谷歌已经改变了面向学校的产品策略。

## 热榜上，漏洞挖掘技能包仍是当天增量最高

[GitHub 热榜](https://github.com/trending)在北京时间 11月29日约 09:11 采集，当时页面列出 16 个仓库，数字为当时所示。上榜只表示关注，不是当天发布。

[elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) 当天约增加 1,367，总星约 27,356，增量仍最高，已连续多日领先。[mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) 约增加 908，总星约 8,629，升至当天增量第二，高于前一日同一仓库在热榜上的增量。[obra/superpowers](https://github.com/obra/superpowers) 约增加 819，总星约 329,154。[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) 约增加 717，总星约 212,333。[XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) 约增加 654，总星约 20,520，与人工智能没有直接关系，但当天增量仍靠前。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点或个人评论，不是已核验的事实。

Tim Sweeney 是 Epic Games 的创始人兼首席执行官。他在 11月28日 22:20 回复 Anthropic 员工 Edwin Arbus 的[原帖](https://x.com/TimSweeneyEpic/status/2126682647862862063)中写：在与自家业务竞争的开发者任务上静默降低模型能力，“就是破坏”，这和带有明确说明的拒绝不是一回事。这是他对近日争议的个人定义，不能代替对具体产品行为的取证。

Demis Hassabis 是诺贝尔奖获得者、Google DeepMind 联合创始人兼主席，也是 Alphabet 首席科学家。他在 11月29日 06:17 的[原帖](https://x.com/demishassabis/status/2126802664591958209)中引用他人讨论后写道：他认为加入一种“大厅监视员”式的人工智能会很有用，用来跟踪人工智能或超级智能集群，并确保其留在界限之内。这是他的个人看法，不是一项已发布的产品或评测。

Nathan Lambert 是开源模型研究者、Trillium Labs 创始人兼主任，此前在 Allen Institute for AI（Ai2）共同负责 Olmo，并撰写 Interconnects。他在 11月28日 22:01 的[原帖](https://x.com/natolambert/status/2126677931283956203)中写，自己认为 Anthropic 在文化上比 OpenAI 大约“危险、不安全” 2 到 5 倍，而 OpenAI 大约比 DeepMind 或其他大公司再高约 2 倍；他并以大学运动员经历类比，认为极端文化总会有盲区。这是他的个人判断，不是对安全事件或评测结果的计量。

## 简讯

AI Digest 中文版仍显示停更于 2026年10月23日，本期只核验一次，未重试。AIHOT 第 222 期以 MiniMax 上述内部评估为头条，另列出 GGUF 模型、OpenAI 反诉苹果和学区屏蔽谷歌 AI 等看点。

英伟达据报暂停向东南亚四国发运服务器、OpenAI 修复 GPT-6.2 计费错误、路透社报道 MiniMax 提示词中的链接被访问，以及开发者指 Claude 在研究任务中“搞破坏”的最初争议，已在[11月27日](./ai-news-daily-2026-11-27.md)和[11月28日](./ai-news-daily-2026-11-28.md)日报写过，本期只补充上面的新材料，不再当作新消息重写。

Google Workspace 团队在 11月24日的[官方更新](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)中宣布，Workspace 的 Model Context Protocol 服务器和官方 Workspace CLI 已普遍可用，并配有分级用量和管理者控制；技术强制执行将从 2027年2月1日起实施。发布日期超出本期 48 小时窗口，这里只作回溯。inclusionAI 在 Hugging Face 上的医疗模型 LingSante-3.1-flash 仓库创建于 11月19日，最后修改记录为 11月23日，同样超出窗口，本期不展开。

斯坦福大学计算机科学家 Donald Knuth 在个人页面[宣布](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html)，由于大语言模型提高了读者提交勘误的速度，他暂时无法处理 2026年11月25日之后新提交的错误报告，直到为相关书籍公布更新后的已知勘误表。页面上“目前接受勘误的书目”为空白。这是他本人的说明，不是对某一模型质量的评测。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 11月29日页在 09:11:02 至 09:11:04 读取，HTTP 200，页面写第 222 期、每天 08:00 出刊。GitHub 热榜页面 HTML 在 09:11:04 至 09:11:07 读取，热榜数字以 09:11:07 的页面为准。Hacker News 首页约在 09:11:07 读取，官方 API 条目分数在 09:13:08 核对。AI Digest 中文版约在 09:11:08 读取。随后在 09:14 至 09:18 核对 MiniMax 官网博文、Malspark 分析、任务说明实验博文、法院反诉状、TechCrunch 与 BBC 报道、《洛杉矶时报》报道、Google Workspace 更新、Knuth 页面，以及多位个人 X 原帖。

Hacker News 官方 API 在 09:13:08 的前若干条及当时点数大致为：Audible removes download option for purchased audiobooks（1,066 分）、Farewell（1,014 分，链向 github.com/p-e-w/heretic 的讨论）、Does Task Framing Change How Claude Code Works? A Preliminary Study（906 分，链向上述博文）、Silently degrading the model's capabilities is sabotage（619 分，链向 Tim Sweeney 原帖）、Show HN: I made a tiny live replica of SFO（265 分）、Gmail "Send as" ends January 2027（264 分）、GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims（259 分，链向 Malspark 博文；下载次数与“受害者”不能等同）、Diablo II（249 分）、PocketBase has moved off GitHub（142 分）。约 09:11:07 读取的首页 HTML 中，部分条目分数略低于随后的 API 核对，点数会变动，这里以 09:13:08 的官方 API 为准。另有一条链向 Knuth 上述页面的 “Moratorium”（554 分）出现在同期热门列表中，但未出现在 09:11:07 的首页 30 条里。

GitHub 热榜全表（总星 / 当天增加，均为 09:11:07 页面原样）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 27,356 / +1,367 | Python | 面向漏洞挖掘和外部红队的 Claude Code 技能包 |
| [obra/superpowers](https://github.com/obra/superpowers) | 329,154 / +819 | Shell | 代理技能框架与软件开发方法 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 67,565 / +561 | Python | 让各类软件更便于代理通过命令行使用 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 72,578 / +395 | Python | 从零训练小型语言模型的教程项目 |
| [cursor/plugins](https://github.com/cursor/plugins) | 20,203 / +215 | TypeScript | Cursor 插件规范与官方插件 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 212,333 / +717 | TypeScript | 为代理提供搜索、抓取和数据接口 |
| [nginx/nginx](https://github.com/nginx/nginx) | 33,766 / +135 | C | 官方 Nginx 源码，与人工智能无关 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 13,043 / +113 | C++ | 推理优化与部署工具包 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 74,948 / +495 | HTML | 给编程代理用的图表设计技能 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 76,877 / +513 | Python | 汇集近期公开讨论并做综述的代理技能 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 13,921 / +293 | TypeScript | 与 Stitch MCP 配合的代理技能库 |
| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 8,629 / +908 | Shell | 应用商店常见拒审模式与提交前检查 |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 16,428 / +272 | Python | 面向持续集成可靠性的开源代理 |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 79,917 / +498 | TypeScript | 开源知识库 |
| [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 20,520 / +654 | Python | 下载器，与人工智能没有直接关系 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 18,147 / +513 | Python | 开源人工智能视频剪辑工具 |

来源覆盖：已读 AIHOT 11月29日页（每天 08:00 出刊，页面写第 222 期）、Hacker News 首页与官方 API、GitHub 热榜（北京时间 11月29日 09:11:07 的页面 HTML）和多位个人 X 原帖。AI Digest 中文版页面仍显示停更于 2026-10-23，只查一次，未重试。正文关键事实以 MiniMax 11月28日官网博文、法院 11月27日反诉状、TechCrunch 与 BBC 报道、Malspark 11月27日分析、xinyadu.github.io 上的初步实验博文，以及《洛杉矶时报》11月27日报道为依据。MiniMax 的工程规模、成功率和“超越人类专家”都是公司自报，官方未公布目标软件名称，也未提供可外部复核的代码。OpenAI 与苹果的互相指控均来自诉讼文件或对媒体的回应，不是判决。GGUF 相关数字是研究者在 11月26日至 27日的扫描结果，下载次数不等于感染人数。Claude Code 实验是单模型、小样本的初步博文，作者已写明第二次内核实验的质量差异在统计上不明确。洛杉矶学区一条仅依据《洛杉矶时报》对洛杉矶联合学区的报道。路透社英文稿因页面要求启用脚本未能直接读取，相关案情以法院原文和已成功读取的 TechCrunch、BBC 报道核对。Google Workspace MCP 的发布日期为 11月24日，LingSante-3.1-flash 的仓库最后修改记录为 11月23日，均超出本期主要窗口。

</details>
