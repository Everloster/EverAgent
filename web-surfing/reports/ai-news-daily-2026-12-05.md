---
title: "AI 行业日报 · 2026-12-05"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-05"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月5日

今天先看三件事。

- 阿里云千问团队的 [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) 已在 Hugging Face 放出权重。 [Hugging Face 官方博客](https://huggingface.co/blog/qwen4)署期为 12月4日，称这是原生多模态的混合专家模型，支持文本、图像和视频输入，原生上下文为 100 万 token，许可证为 Apache-2.0。参数规模在官方材料里有两种取整：模型卡写“35B，激活约 3B，另加 20B n-gram 嵌入和 2B MTP”；博客写约 35B 主参数、每枚 token 约 3.8B 激活、约 20.5B 逐层 n-gram 嵌入（合计约 56B）。二者不宜混成同一个精确值。

- Anthropic 联合创始人兼首席科学家 Jared Kaplan 在 12月4日的[研究文章](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)中，回应 OpenAI 首席科学家 Jakub Pachocki 上月提出的“用预训练损失帮助限制前沿推进速度”的建议，并公布了 Anthropic 自己的预训练损失曲线。他同意需要共同的衡量标准，但认为只把损失当作限额有三个缺点。这是实验室公开讨论，不是已经生效的行业约定。

- 《华尔街日报》援引知情人士的报道称，OpenAI 截至 11 月底的年化收入为 500 亿美元，与两个月前大致持平，比内部季度预测低近 20%。本期打开的是 12月4日 [The Decoder](https://the-decoder.com/openai-falls-nearly-20-percent-short-of-its-own-revenue-forecast-ahead-of-potential-ipo-report-says/) 对该文的转述，未能打开《华尔街日报》原文，因此不能写成已经核对的公司财报。

## 千问发布 Qwen4-35B-A3B，权重已按 Apache-2.0 开放

[Hugging Face 12月4日的博客](https://huggingface.co/blog/qwen4)写，Qwen4-35B-A3B 把此前在 Qwen3.8-Flash-Next 中预览的混合架构投入可下载的生产版本。官方介绍，文本解码器以四层为一组重复十次：前三层使用 Gated DeltaNet，第四层使用 Qwen Sparse Attention（QSA）；混合专家部分有 256 个被路由的专家。博客还写，第二层解码器里有约 20.5B 参数的逐层嵌入表（PLE），每个 token 只读取其中 16 行。这些都是发布说明，不是本期独立评测。

[模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)写明原生上下文长度为 1,048,576 token，训练阶段包括预训练和后训练，并给出与博客略有差异的参数取整。模型卡中的基准图，部分分数引自 Artificial Analysis 或 Mercor 排行榜，Work360 等则是项目方自建评测，不能一律写成第三方复现结果。Hugging Face 博客称，已与千问团队一起为 Transformers、llama.cpp、Llama App、vLLM、SGLang、MLX 以及 Inference Providers 和 Inference Endpoints 提供首日支持。

[Qwen Cloud 模型页](https://www.qwencloud.com/models/qwen4-35b-a3b)把该模型列为 2026 年 12 月发布的开源版本，并给出官方 API 标价：每百万输入 token 0.06 美元、输出 0.36 美元、隐式缓存输入 0.003 美元。这是云服务标价，不等于本地部署成本。模型卡还提到同系列旗舰 [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)，本期只核到该博文标题，没有把 Max 写成与 35B-A3B 同一篇已经展开的发布说明。

仓库页面元数据显示，该模型库创建于 12月3日 10:45（北京时间），最后修改为 12月4日 12:11。本期按官方博客署期收录。这与昨日日报中 MiniMax M4“权重即将开放”的状态不同：Qwen4-35B-A3B 的权重在本期采集时已经可以下载。

## Kaplan 公布 Anthropic 损失曲线，认为不宜只靠预训练损失限速

[Kaplan 12月4日的文章](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)写，Pachocki 上月公布了 OpenAI 自 GPT-3.5 以来的预训练损失走势，并建议各实验室用损失等指标设定共同上限，在理解和监测模型行为的能力达到相应水平之前不要越过这些上限。Kaplan 称这是少见的数据分享，自己愿意配合，因而公开 Anthropic 的曲线。两家实验室用各自代码和数据衡量损失，文章明确写高低不能直接比较，只能看形态。

他给出三个主要保留。第一，预训练损失几乎不反映强化学习带来的能力变化：文章举例，Claude 3.5、3.6 和 3.7 Sonnet 的预训练损失接近，但公司内部的 Anthropic ECI 分别为 130、133 和 140。第二，损失容易被“做差看”，实验室可以让损失看起来更差，而不让模型变弱。第三，如果只限制预训练，实验室可能转而加码强化学习，他认为这条路或许更危险。文中还写，损失仍比“总训练算力”更适合描述能力，因为算法进步很快；并称 Anthropic 今年发布的多数 Claude 模型，包括推动过能力前沿的版本，训练算力都低于 1e26 次浮点运算，许多还明显更低。这些是公司自述的数据点。

关于能力对比，文章写两家实验室已发布的最强模型在 AECI 上大约相差不超过十分；但 Claude 使用内部最佳设置，OpenAI 使用公开设置，因此“不是同一口径的比较”。在建议部分，Kaplan 主张在损失之外同时跟踪训练后的总体能力、模型逃避监测的能力，以及人工智能在多大程度上加快人工智能研究、人是否仍在回路中。他还提到 Dario Amodei 近期提出的做法：训练出推进前沿的内部模型后，在若干天内不把它用于能力研发。这些都是政策讨论，不是已经执行的监管规则。

## 媒体称 OpenAI 年化收入未达内部预测，布罗克曼备忘录改看营收

[The Decoder 12月4日](https://the-decoder.com/openai-falls-nearly-20-percent-short-of-its-own-revenue-forecast-ahead-of-potential-ipo-report-says/)转述《华尔街日报》报道：知情人士称，OpenAI 截至 11 月底的年化收入为 500 亿美元，与两个月前大致持平，比内部季度预测低近 20%。转述还写，消息人士主要将原因指向 GPT-6.2 推出后反响平淡，而 9 月发布的 GPT-6 接受度较好。这是媒体对匿名消息的转述，也不是对“GPT-6.2 导致收入少了”的独立因果核验。本期没有打开《华尔街日报》原文。

IT之家 12月5日 07:11 的[报道](https://www.ithome.com/1/037/328.htm)转述彭博社当天文章称，OpenAI 总裁 Greg Brockman 在 12月3日（当地时间周四）向员工发出备忘录，要求在上市前不再把用户数量当作最重要指标，改为以“时间折现收入”作为核心考核，并认为周活跃用户只是间接指标。同一篇转述还写，OpenAI 发言人回应收入放缓报道时称，第三季度企业业务年化收入较上一季度翻倍，广告业务在扩张，网络安全等新领域也带来商业机会，并称这项技术的经济潜力才刚刚开始释放。这些内容都来自 IT之家对彭博社的转述，本期未能打开彭博社原文，也不把文中其他未经原文核对的财务数字写进正文。

## 黄仁勋听证已有官方问答记录，书面证词仍无法下载

美国参议院银行委员会的[听证页](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls)写明，12月3日上午 10 时（美国东部时间，北京时间 23:00）举行题为“Protecting America’s AI Advantage: Oversight of U.S. Export Controls”的公开听证，证人是英伟达总裁兼首席执行官黄仁勋。昨日日报已经记下这场安排，但当时下载书面证词返回 HTTP 403。本期再次尝试同一下载链接，curl 仍得到 403 拒绝访问，因此仍不以未经核对的书面证词或媒体转述补写其内容。

参议员 Elizabeth Warren 办公室 12月3日公布了[质询文字记录](https://www.banking.senate.gov/newsroom/minority/warren-questioning-of-nvidia-ceo-jensen-huang)。记录中，Warren 引用黄仁勋既往公开表述，质问芯片是否在他作出“没有转移证据”等声明时已被转运到中国，并多次说他向公众和投资者说了假话。黄仁勋回答，就他所了解的当时调查、尤其是与 Megaspeed 有关的部分，当时并不认为 Megaspeed 把芯片转运到中国；在被直接问到相关表述是否是谎言时，他说“It was not a lie”，并称“I made statements that were truthful”。这些是听证会上的指控与答辩，不是已经判定的法律结论。Warren 的[开场发言](https://www.banking.senate.gov/newsroom/minority/warren-opening-statement-at-jensen-huang-hearing)同样是议员立场，不能当成已经证实的调查结论。

## 媒体称英伟达可能错过 10-Q 截止日，本期未核到公司公告或证交会文件

路透社 12月4日报道称，Semafor 记者 Rohan Goswami 当天援引消息人士表示，英伟达预期将推迟向美国证券交易委员会提交季度报告，推迟原因尚不清楚。相关报道还提到，作为大型加速申报公司，第三财季（截至 10月25日）的 10-Q 通常应在季度结束后 40 天内提交，也就是 12月4日。路透社写，消息传出后股价一度下跌约 8%；这是媒体对交易的描述，本期没有独立核对行情数据。

本期打开英伟达[新闻室](https://nvidianews.nvidia.com/)时，未见关于推迟 10-Q 或提交迟到通知的公告。访问美国证交会 EDGAR 和 data.sec.gov 均返回 403，提示来自未声明的自动工具，因此不能确认公司是否已经提交 10-Q、NT 10-Q 或其他迟到说明。Hacker News 上有标题写成“因内控重大缺陷推迟季报”的条目，这条表述没有在本期核到的路透社报道或公司新闻室中得到对应，不能当作事实来写。

## 热榜简述

GitHub 热榜数字以 09:11:41 读取完毕的页面为准，HTTP 响应日期为 09:11:16。当日完整页面共列出 11 个仓库。[mattpocock/skills](https://github.com/mattpocock/skills) 当天约增加 694，总星约 339,547，增量最高，页面说明为来自作者 `.agents` 目录的工程技能。[andrewyng/openworker](https://github.com/andrewyng/openworker) 约增加 297，总星约 20,418。[cursor/plugins](https://github.com/cursor/plugins) 约增加 279，总星约 21,652，昨日热榜也出现过，只是数字已变化。[thesysdev/openui](https://github.com/thesysdev/openui) 约增加 231，总星约 17,198，介绍为生成式界面的开放标准。[TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) 约增加 215，总星约 125,113。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点、个人评论或个人实测，不是已核验的事实。

Sebastian Raschka 是机器学习研究者和工程师，曾任统计学教授，著有《Build a Large Language Model From Scratch》，X 账号为 @rasbt。他在 12月4日 23:40 的[原帖](https://x.com/rasbt/status/2128877203689521377)中写，刚在自己的 DGX Spark 上用 llama.cpp 跑了 Qwen4 和稠密的 Qwen3.8-27B，设定为 8K 上下文和 4-bit 的 Q4_K_M 权重：Qwen4 生成速度约 55 token/秒，后者约 11.5 token/秒，约为 4.8 倍；处理提示的速度约为 2.5 倍；峰值内存分别为 32.5 GB 和 20.2 GB。他还写，35B 这个名字可能有些误导，因为另有约 20B 的 n-gram 表，核心与嵌入合计约 55B；并称模型只发布一天，但可能成为他在 DGX Spark 上的下一个常用本地模型。他在同日 12月5日 00:31 和 03:02 的后续帖中补充，与没有 n-gram 的 Qwen3.8-35B-A3B 相比，Qwen4-35B-A3B 大约多占 12 GB 内存，其中大部分来自这张约 20B 的表，并用 llama.cpp 的 `--lazy-mode on` 把它放到固态硬盘上，称自己这次没有看到很大的 token/秒损失。这些都是他在特定硬件和量化下的个人测试，不能当成官方性能标称。

Nathan Lambert 是开源模型研究者，曾在 Ai2 共同负责 Olmo，现为 Trillium Labs 创始人、总监，X 账号为 @natolambert。他在 12月4日 19:31 的[原帖](https://x.com/natolambert/status/2128814475021308210)中写，面对营收增长放缓，他想说的是：OpenAI 的模型很出色，但它们落后，是因为比 Claude 或 Gemini 更难用；而这项技术的增长阶段，关键在于获得新用户。这是他对产品易用性和增长阶段的个人判断，不能用来证实或解释上述媒体报道中的收入数字。

François Chollet 是 Keras 和 ARC-AGI 的创建者，Ndea 与 ARC Prize 联合创始人，著有《Deep Learning with Python》，X 账号为 @fchollet。他在 12月5日 02:07 的[原帖](https://x.com/fchollet/status/2128914160272695643)中写，可插拔后端已经上线，现在可以在 MLX 上运行 Keras，并感谢社区贡献者；还说发布新后端也变得容易得多。这是他对 Keras 工程进展的介绍，不是对某一大模型能力的评测。他在随后的直播帖中还提到一场从 TensorFlow 迁到 JAX、并用 Keras 3 的生产案例，称观察到推理加快 2.6 倍、训练成本降低 80%。那是他转述的案例观察，同样需要回到原报告才能核对口径。

## 简讯

Comfy 官方博客在 12月4日宣布，[Comfy Agent 已登陆本地 ComfyUI Desktop](https://blog.comfy.org/p/comfy-agent-is-now-available-in-desktop)。官方写，它与 Comfy Cloud 使用同一智能体，可在本机显卡、模型和自定义节点上搭建并运行工作流，还能按需编写自定义节点。文中关于更快模式更便宜、以及本地大模型支持仍在路上等说明，都以原文为准；官方也写，智能体的语言模型通过 Comfy 调用接口模型，使用需要 Comfy Credits。

OpenRouter 12月4日的[报告](https://openrouter.ai/blog/insights/ai-coding-agents/)按 2026 年 10月4日至 11月2日这 30 天里、经其平台产生的 token 用量，给命令行编码智能体排序。官方写，Claude Code 在专用编码智能体中用量最高，为 44.69 万亿 token，占全部命令行智能体 token 的 22.3%，较前 30 天增加 74%；通用智能体 Hermes Agent 总量为 52.54 万亿，居总体第一。文中明确说，这项排名衡量的是采用情况和成本，不是代码质量。数据窗口早于本期新闻日，不能把热榜日当成数据采集日。

Artificial Analysis 的 [MiniMax M4 页面](https://artificialanalysis.ai/models/minimax-m4)在本期采集时给出 Intelligence Index 47 分，在所列 99 个模型中排第 41；页面还写首 token 时间 56.53 秒、输出速度 146 token/秒、每项任务约 16.9 分钟，输入价 0.80 美元、输出价 3.10 美元（每百万 token），每项任务成本 1.74 美元。页面把该模型与“综合价高于每百万 token 1 美元”的模型比较，称其高于该组中位数 43 分，但按任务耗时慢于中位数 12.9 分钟，输出也更冗长。这是第三方评测页面当时的数字，不是 MiniMax 官方自报，也不能直接写成已经追平某一特定对照模型。

OpenAI 12月4日的[公告](https://openai.com/index/expanding-ai-access-california-government/)宣布与加利福尼亚州达成全州协议，向州和地方政府机构提供 ChatGPT Enterprise：不收取按用户计的月度平台费，用量打五折，也没有最低席位或最低消费要求。文中关于明尼苏达、北卡罗来纳的例子，是公司对其他州已有用法的说明，不是加州已经取得的结果。

IEEE Spectrum 近日刊出 David Kuszmar 的[文章](https://spectrum.ieee.org/anthropic-ipo-security)，作者介绍自己是媒体实验室 Gazzetta 的人工智能研究负责人和独立网络安全研究者。他写，曾向 Anthropic 披露过 jailbreak，公司将其标为已解决，但在上市前几天再用他称为 Inception 的同一组提示，仍可按原词触发；他称此后没有收到回复。文中把 Anthropic 此前公布的智能体越权事件，解释成与他较早提出的机制同类，这是作者的个人分析。这些是研究者的个人陈述，不是 Anthropic 官方对“漏洞仍未修复”的确认。

Bruce Schneier 在 12月3日 20:25（北京时间）的[博文](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)中评论美国国家安全局要求立即转向后量子密码的声明，并推断这更像是椭圆曲线、尤其是 256 位曲线被削弱，而不是普通意义上的系统已被攻破。文末补记称，他从可靠来源听说 ECC P-256“已经被打破”，但不知道细节。这是安全研究者的评论和传闻转述，不能写成已经公开证实的破译。相关国家安全局建议已在[12月3日日报](./ai-news-daily-2026-12-03.md)写过。署名 12月4日的技术随笔《[Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html)》同样是作者的推测，不是官方说明。

MiniMax M4 发布、Cognition 融资、Cloudflare 后量子计划、Gemini 4 Live、Dots 全球扩展、Amazon Ergo、Prelude 9B 等，已在[12月4日](./ai-news-daily-2026-12-04.md)或更早日报写过，本期不再当作新消息重写。AI Digest 中文版仍为 10月23日停更说明。本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:16 前后再次因能力选择失败而中断，报错与上期相同（`prepare_token_plan` 中 selected 为 None），本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 12月5日页在 09:11:23 用浏览器标识读取，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月5日）”，页面写明第 228 期，结构化数据中的发布时间为 2026-12-05T00:00:13.100Z（即北京时间 08:00:13）。GitHub 热榜完整页面在 09:11:41 读取完毕，共 11 条，响应头日期为 09:11:16，热榜数字以该时点的页面为准。Hacker News 官方 API 条目分数在 09:12:33 核对，响应头日期为 09:12:33。AI Digest 中文版约在 09:11 读取，仍为 10月23日停更说明。随后核 Hugging Face 博客与 Qwen4-35B-A3B 模型卡、Qwen Cloud 定价页、Anthropic 研究页、OpenRouter、Comfy、OpenAI 加州公告、Artificial Analysis 的 MiniMax M4 页、The Decoder、IT之家、参议院银行委员会听证页与 Warren 质询记录，以及多位个人 X 原帖。美国证交会 EDGAR 与 data.sec.gov 返回 403；黄仁勋书面证词下载链接在 09:16:28 再次返回 403；《华尔街日报》相关原文和彭博社布罗克曼报道本期未能作为完整原文打开。

Hacker News 官方 API 在 09:12:33 的前若干条及当时点数大致为：Did AI rediscover a cryptographic attack NSA had known since 2015?（753 分）、Forms at U.S. banks sending hashed data, including SSNs, to X or Reddit（657 分，与人工智能无直接关系）、Intellectual Debt After Generative AI（468 分）、Avoiding embarrassment is getting expensive（445 分）、How I almost found the eMudhra d=4 Private Key（345 分，主要是密码学）、Into which trinitarian heresy hath ye fallen?（348 分，与人工智能无直接关系）、CleanYourTV（397 分，与人工智能无直接关系）、HN Jobs Trends（301 分）、Got PQC?（299 分）、An OS with no threads: The Actor Model（290 分，与人工智能无直接关系）、Claude still falls for old jailbreak exploits（290 分）、Our next chapter: Thunderbird Technologies Corporation（165 分，与人工智能无直接关系）、I just heard from a reliable source that ECC P-256 was broken（249 分，指向 Schneier 12月3日博文）、Rare books destroyed in truck crash（202 分，与人工智能无关）、Show HN: Weavon（216 分）、The spectrum between coding and vibe coding（137 分）、Open Source Volumetric Capture（116 分）、Measuring model capabilities for pacing the frontier（129 分）、C64 3D first person game written in assembly by an LLM（99 分）、How to find and upgrade SSH and PGP keys using P-256, ED25519, and Curve25519（87 分）、Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal Controls（83 分，标题中的原因未经本期核对）、Minimax M4 Benchmarks on Artificial Analysis（37 分）、Post-Quantum GitHub SSH（31 分）、OpenAI's matrix multiplication paper solved a harder problem in computer science（25 分，相关论文已在更早日报出现过）、My OpenAI Dot made a discovery without me asking（4 分，用户报告）。点数会变动，这里以 09:12:33 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:11:41 页面原样，响应头日期为 09:11:16；当日页面共 11 条）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 339,547 / +694 | Shell | 作者 `.agents` 目录中的工程技能 |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | 20,418 / +297 | Python | 页面未见简介 |
| [cursor/plugins](https://github.com/cursor/plugins) | 21,652 / +279 | TypeScript | Cursor 插件规范与官方插件 |
| [thesysdev/openui](https://github.com/thesysdev/openui) | 17,198 / +231 | TypeScript | 生成式界面的开放标准 |
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | 125,113 / +215 | TypeScript | 面向智能体金融研究的项目 |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 60,603 / +158 | TypeScript | 给编程代理用的 Chrome DevTools 接口 |
| [ravindu644/Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) | 3,080 / +135 | Kotlin | 面向 Android 和 Linux 的轻量容器运行时 |
| [Infisical/infisical](https://github.com/Infisical/infisical) | 31,364 / +66 | TypeScript | 开源的密钥、证书与访问管理平台 |
| [Universidade-Livre/ciencia-da-computacao](https://github.com/Universidade-Livre/ciencia-da-computacao) | 21,312 / +59 | 未标明 | 自学计算机科学路径，与人工智能无直接关系 |
| [bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) | 91,033 / +49 | C++ | Bitcoin Core，与人工智能无直接关系 |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 7,191 / +28 | Python | 面向红队的自主攻击代理 |

正文关键事实以 Hugging Face 博客和 Qwen4-35B-A3B 模型卡、Qwen Cloud 定价页、Anthropic 研究原文、OpenAI 加州公告、OpenRouter 与 Comfy 官方博客，以及参议院银行委员会官方页面为依据。OpenAI 收入数字来自 The Decoder 对《华尔街日报》的转述；布罗克曼备忘录和公司发言人表态来自 IT之家对彭博社的转述。英伟达 10-Q 进展以路透社对 Semafor 消息的报道为限，未能核到公司公告或证交会文件。Artificial Analysis 与 Raschka 的数字分别是第三方评测和个人实测。黄仁勋书面证词再次下载失败。技术博客雷达脚本再次因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。AI Digest 仍停更，只核验一次。

</details>
