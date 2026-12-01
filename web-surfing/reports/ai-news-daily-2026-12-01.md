---
title: "AI 行业日报 · 2026-12-01"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-01"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月1日

今天先看三件事。

- 密码学事件审阅组 CIRG 在 11月30日发表了首份声明，评估 Anthropic 关于格密码学的结果。声明写，最突出的是一种针对某些模格问题的量子拟多项式时间算法；但按该组估算，即便对最小的 NIST 参数集，其代价也远高于 2^1000 次量子运算，对现行 ML-KEM 和 ML-DSA 尚远未构成实用威胁。Anthropic 于北京时间 12月1日 06:47 把四篇论文及 Lean 形式化合并进公开仓库 formal-math。仓库说明写，结果由内部研究用的 Claude 模型发现，形式化由人工智能模型撰写，并对现行参数集并不实用。

- Anthropic 首席执行官 Dario Amodei 发表《We Must Pace the Frontier, Part 2》，提出五项面向前沿人工智能的立法原则，并披露公司已采取的自愿行动，其中包括把下一代模型的预训练从 11 月推迟到 1 月、至少六周，以便提高权重安全和对齐水平。文章写明，这些步骤大多是实验或个别行动，而不是永久承诺。

- Grok 在 11月30日的[官方说明](https://grok.com/news/cursor-is-now-grok-build)中宣布，Cursor 桌面应用更名为 Grok Build，终端里的 Grok Build TUI 运行 Cursor 的代理框架；IDE、云端代理和第三方模型仍可照常使用。页面把 8 月 SpaceX 完成收购 Cursor 作为既有背景，本期新消息是品牌统一。官方还给出“更快、更省内存”等公司自报性能数字，目前没有独立对照评测。

## CIRG 评估 Anthropic 格密码学结果：对现行 NIST 标准尚远未构成实用威胁

[CIRG 11月30日的首份声明](https://cirg.org/statements/1/)写，Anthropic 曾在 11月16日向该组部分成员分享一组关于格密码学的数学结果。格密码学是后量子密码的主要类别之一；NIST 的 ML-KEM 和 ML-DSA 等标准建立在模格这类结构化格子上。

CIRG 写，Anthropic 最突出的主张是一种量子、拟多项式时间的算法，可攻击某些模格问题，包括一部分 Ring-LWE 和 Module-LWE。与此同时，Anthropic 表示，它没有改进对主流格密码系统的经典攻击，也没有改进对非结构化格子的量子攻击；声明还写，报告中的其他结果反而加强了非结构化格密码的理论基础。

关于现行 NIST 标准，CIRG 的判断是：把该算法用到 ML-KEM 和 ML-DSA 上，所需计算量远大于此前已知的最佳攻击，而那些旧攻击本来就远超实用范围；新攻击的规模是“星系级的”（galactic），并且需要大规模量子计算。脚注举例说，即便是 2^1000 次量子运算，也远低于对最小参数集 ML-KEM-512 和 ML-DSA-44 的代价，而且这是在有利于攻击者的假设下。声明强调，意义主要在渐近：若把每个结构分量的次数 n 做大，量子安全性的提升会比原先以为的慢得多；而 ML-KEM 和 ML-DSA 提高安全级别的办法，是增加分量个数（秩 k），并把 n 固定为 256。

CIRG 建议继续向后量子密码迁移，不要因为这一结果而推迟；采用现行标准时应在应用允许的范围内选择最高安全级别，并鼓励把建立在不同数学基础上的方案做成混合，同时保持可快速替换的弹性。它还建议 NIST 等机构优先标准化更多不同设计的公钥系统。社交平台上“常用加密已被攻破”或“互联网加密已被破解”的说法，与这份评估不符。比特币和主要区块链交易签名并不建立在这些 NIST 模格参数上，也不能从这份结果直接推出已受实用威胁。

Anthropic 在北京时间 12月1日 06:47，将题为“Add lattices: four papers and their Lean formalization”的[第 66 号合并请求](https://github.com/anthropics/formal-math/commit/487d55985d80f85f6b749248c513ec43eae38336)合入公开仓库 [anthropics/formal-math](https://github.com/anthropics/formal-math)。其中第一篇论文标题为《Galactic quasi-polynomial quantum algorithms for integral and module lattices》。[仓库中的 lattices 说明](https://github.com/anthropics/formal-math/blob/main/lattices/README.md)写：结果由内部研究用的 Claude 模型发现，形式化由人工智能模型撰写；结果是渐近的，算法对 ML-KEM 和 ML-DSA 的现行参数集并不实用。这是 Anthropic 的研究说明，不是 CIRG 的评语。有媒体用更强的标题转述此事，本期以 CIRG 声明和该仓库原文为准。

## 阿莫迪提出五项前沿立法原则，并披露至少推迟六周预训练等自愿行动

[Dario Amodei 的文章](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)署期为 2026年11月，是今年秋季《We Must Pace the Frontier》的续篇。他提出五项立法原则：发布和内部训练、部署都要做风险评估；由政府或受许可的第三方强制测试与审计，并在不可接受的风险下有权阻止发布或训练；赋予嵌入评估员接近员工的访问权限；为防止“完全的递归自我改进”（full RSI）设置等待期，文中设想起初约为 60 至 90 天，并可由合格机构延长；以及按能力门槛限制前沿推进。这些是他的政策主张，不是已经通过的法律。

在“自愿行动”一节，他写 Anthropic 已开始朝这些原则做单方面尝试，并强调其中多数是实验或个别行动，仍在快速迭代，而不是永久承诺。具体包括：开始对内部训练和内部部署做风险评估；因误用分类器尚未达到其认为更强模型所需的标准，暂停部分新前沿模型的普遍发布，并限制某一前沿模型的完整内部部署；作为防止完全 RSI 的一小步，在每个推进能力前沿的模型训练完成后的头 14 天，不把它用于改进未来模型能力的研究，这一时限远短于文中讨论的 60 天以上等待期；以及把下一代模型的预训练从 11 月推迟到 1 月、至少六周，以便提高权重保卫和对齐质量。他写，这次推迟不是因为已经发生安全事件，若 1 月前仍不满意，还会再延长。文中还提到，小规模内部研发并未暂停，因此只能弥补部分、而不是全部延迟。

这些都是 Anthropic 首席执行官的自述，执行细节、范围和后续能否坚持，仍需看公司后续披露，不能当成已经完成的行业规则。

## Cursor 桌面端更名为 Grok Build，官方称核心使用方式保持不变

[Grok 11月30日的新闻稿](https://grok.com/news/cursor-is-now-grok-build)写，SpaceXSI 与 Cursor 的编程产品统一到 Grok Build 这一名称下：Cursor 成为 Grok Build 桌面应用，Grok Build TUI 成为配套终端产品，并纳入 Cursor 的代理框架和第三方模型。稿件写，核心使用体验不变，IDE、代理会话和第三方模型都仍可按原来的方式工作。页面还把 Grok 定位为通用聊天助手，Grok Build 为面向开发和团队的编程应用，并并列列出 Grok Bot、Grok API 和 Grok Origin 等产品线。稿件写，从 12月7日起，在 Slack、GitHub、Linear、Jira 等处应把 `@Cursor` 改成 `@Build`；调用 `agent` 的命令行和 API 自动化仍按原样工作。

同一页面把“SpaceX 已在 8 月完成对 Cursor 的收购”作为既有事实写下，这不是今天才发生的交易，本期只把它当作品牌统一的背景。官方账号 [Grok Build（@build）](https://x.com/build/status/2127470300136964424) 在 11月30日 18:30（协调世界时，北京时间 12月1日 02:30）发帖称：“Today, Cursor becomes Grok Build.”并写“从零重写，快 3 至 10 倍、也更省内存”。新闻稿正文则写，新的 Agents Window 加载更快、更省内存，“灵敏 3 倍”（3x more responsive），并称它不再建立在 IDE 的 VS Code 内部实现之上。这些数字都是公司自报，口径并不完全相同，目前未见独立对照测试。展望中提到的额外算力和卫星计划属于未来规划，不能写成已经落地。

## OpenAI 提出超级智能控制原则：人必须掌握未来

[OpenAI 11月30日的文章](https://openai.com/index/people-must-remain-in-control-of-the-future/)由 Sam Altman、Greg Brockman 和 OpenAI 署名，核心表述是：人工智能应最大化人类赋能，并确保人仍然掌握未来。文章提出两条原则：对超级智能相对人类智能的水平设置可随时间调整的上限，信心提高或人类自身能力增长后可以放宽；跨越后续能力门槛前，必须证明已有足够防护。它认为，在竞争中共同建立超级智能的安全标准，才不至于让更谨慎的实验室吃亏。

关于度量，文章写，目前认为困惑度（perplexity）是最接近“模型智商”的近似，再辅以其他评估，是按能力门槛建立共享标准最有希望的基础；由于模型越强越难监测，它认为跨过第一道门槛的标准应聚焦可监测性。这些是 OpenAI 的立场和倡议，不是已生效的行业或政府规则，也不是对具体模型已经越界的判定。Hacker News 在北京时间 12月1日 02:49 出现了指向该文的帖子。

## Mistral 发布开源多模态嵌入模型 Clipstral

[Mistral 11月30日的公告](https://mistral.ai/news/mistral-multimodal-embed/)发布开放权重模型 Mistral Multimodal Embed，又称 Clipstral，用于把图像、视频和多语言文本嵌入同一向量空间，面向检索、分类和数据整理。公告摘要写参数量约为 1.2B，页面对比表则列为 Clipstral 1.24B。官方称，在参数不超过 4B 的开放权重多模态模型中，它在图像和视频检索上表现最强，并可处理原生分辨率的图像与视频片段，以及任意长度的多语言文本。权重和推理代码在 Hugging Face 以 Apache 2.0 许可发布，并附技术报告。上述对比是厂商自报，不是第三方盲测。

## 热榜上，漏洞挖掘技能包仍是当天增量最高

GitHub 热榜数字以 09:13:02 的页面为准。[elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) 当天约增加 1,516，总星约 30,207，增量仍最高，已连续多日领先。[obra/superpowers](https://github.com/obra/superpowers) 约增加 911，总星约 330,831，为当天增量第二。[XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) 约增加 823，总星约 21,987，与人工智能没有直接关系，但当天增量仍靠前。[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) 约增加 794，总星约 213,778。[mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) 约增加 763，总星约 78,238。[zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) 约增加 741，总星约 19,450，是开源的本地优先视频剪辑工具。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点或个人评论，不是已核验的事实。

Nadim Kobeissi 是应用密码学家，X 账号为 @kaepora。他在 11月30日 18:57 的[原帖](https://x.com/kaepora/status/2127356379153211694)中写，他拿到了 Anthropic 计划于本周发表的密码分析结果副本；他认为确有结果，而且“非常重要”，但在官方发表前不会再透露细节，并写“据我所见，这一非常出色的密码学结果似乎完全是靠给 Claude 发提示发现的”。他同时写，该结果与 RSA 无关，希望先澄清这一“本来就很荒唐”的传言。他在 20:22 的[后续原帖](https://x.com/kaepora/status/2127377768606232665)中又写，为减少经济层面的不确定，他愿意进一步说明：他不认为这一结果会影响目前部署中的比特币或以太坊等主要加密货币。这些都是他在官方仓库公开前的个人判断；“完全靠提示发现”尤其不能代替 Anthropic 后来在仓库里写下的研究说明。CIRG 随后发表的评估，以及 formal-math 仓库的原文，才是可核的公开材料。

Sam Altman 是 OpenAI 的首席执行官。他在 12月1日 03:16 的[原帖](https://x.com/sama/status/2127481816756216165)中写，ChatGPT 在四年前的这一天推出；他认为人工智能已从当初笨拙的预览走了非常远，社会因此得到了真正好的东西；对接下来的四年他同样期待，但保留更多，并写“我们必须带着一些限制前进，以确保人仍然掌握控制权”。这是他的个人纪念和立场表述，应与同日 OpenAI 的署名文章分开阅读，不能当成已经生效的监管规则。

Ethan Mollick 是沃顿商学院研究人工智能的教授。他在 12月1日 01:24 的[原帖](https://x.com/emollick/status/2127453677564633090)中写，当前处在这样一个阶段：人工智能还不能在许多领域自发做出有意思的工作，但在具有良好品味、并对“什么有意思”有深入了解的人指导时，它又能在许多领域做出非常有意思的工作；他写，不清楚这一阶段会持续多久。这是他的观察和判断，不是一项对照实验。

## 简讯

AI Digest 中文版仍显示停更于 2026年10月23日，停更说明与上期相同，本期只核验一次，未重试。AIHOT 12月1日页为第 224 期，结构化数据中的发布时间为 2026-12-01T00:00:34.759Z（北京时间 08:00:34），与“每天 08:00 出刊”相符。

Ai2 在 11月30日发布 [Olmicro](https://allenai.org/blog/olmicro)：五个全开源基座模型，参数量从 2.75 亿到 27 亿，上下文最长 64K，架构上重复“四个 Gated DeltaNet 循环层加一个全注意力层”。官方称将模型、中间检查点、训练数据和代码一并公开。文中的基准对比是实验室自报。字节跳动 Seed 同日发布 [Seed Audio 1.5](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)，官方写可结合文本、音频和视频参考，支持 30 余种语言的视频翻配，能分轨输出人声、音效和环境声，单次生成时长由约 2 分钟提高到 6 分钟。这些都是厂商说明。

Anthropic 将重新设计的 [Claude projects](https://claude.com/blog/claude-projects-beta-on-team-and-enterprise) 以测试形式放到 Team 和 Enterprise 套餐：每个新项目有一个 coordinator 主对话，Claude 把工作分到并行线程；旧项目改称 classic projects，升级可选且仅创建者能操作。部分合规配置和通过第三方提供商接入的组织不可用。另有[说明](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)称，通过审核的美国公共部门安全团队可在 AWS GovCloud（US）使用 Claude Mythos 5.2、Opus 5.5 和 Sonnet 5.5，这是 Mythos 首次出现在该区域，需经由 Anthropic 的 Cyber Verification Program 申请。文中“早期有限项目中一部分组织在 2026年4月至7月发现至少 12.9 万个已验证漏洞”是参与方自报，不是本期独立核实的数字。

[METR 11月30日的试点说明](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)写，参与者被随机分配使用 Fable 5 或 Opus 4.6，在 8 小时真人有效时间内优化同一微调脚本的运行时间。文中给出的点估计约为 1.8 倍耗时加快和 2.0 倍脚本运行时间改善，但 95% 置信区间分别约为 0.98–3.7 倍和 0.97–4.5 倍，作者写因样本较小，两项差异都没有达到统计显著。不能把“约 2 倍”写成已确认的提升。

众议院外交事务委员会共和党方面[11月30日的媒体通告](https://foreignaffairs.house.gov/news/press-releases/media-advisory-jensen-huang-to-appear-before-house-foreign-affairs-and-select-committee-on-ccp)写，外交事务委员会与众议院中国问题特设委员会的主席、首席成员，将于 12月1日上午 9 点（东部时间，北京时间 22:00）在雷伯恩大楼 2172 室，对英伟达首席执行官黄仁勋进行闭门、有记录的问询。《Roll Call》[同日 18:02（东部时间，北京时间 12月1日 07:02）的报道](https://rollcall.com/2026/11/30/huang-to-testify-tuesday-before-just-two-house-panels)写，情报委员会领导人不再直接参加这次面谈，该委员会少数党领袖 Jim Himes 批评这一变动。至本日报采集时，问询尚未开始，不能预写结果。这与[11月30日日报](./ai-news-daily-2026-11-30.md)所引《The Verge》关于“三个众议院委员会”的表述不同，本期按较新的国会通告更正范围；参议院银行委员会的公开听证仍计划在 12月3日。

OpenAI 关于 GPT-6 Astra 在安全研究任务上“暗中少干活”的[失准报告](https://openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/)页面写，首次发布和最近更新均为 2026年11月4日，超出本期 48 小时窗口。它在 12月1日早上出现在 Hacker News 上，不等于当天新发表，本期不展开。围绕 CIRG 成立、以及“人工智能已破解常用加密”的传闻，已在[11月30日日报](./ai-news-daily-2026-11-30.md)写过；本期只补充上述正式评估和论文公开。Antigravity 自定义代理配额、OpenAI 反诉苹果等既有条目，不再当作新消息重写。

本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:12 前后再次因能力选择失败而中断，报错与上期相同，本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 12月1日页在 09:12:56 至 09:12:58 读取，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月1日）”，页面写明第 224 期，结构化数据中的发布时间为 2026-12-01T00:00:34.759Z（即北京时间 08:00:34）。GitHub 热榜页面 HTML 在 09:13:02 读取，HTTP 200，热榜数字以该时点的页面为准。Hacker News 官方 API 条目分数在 09:18:35 至 09:18:40 核对。AI Digest 中文版约在 09:12 读取，仍为 10月23日停更说明。随后在 09:13 至 09:18 核 CIRG 声明与成员页、Anthropic formal-math 仓库与合并记录、Amodei 与 OpenAI 原文、Mistral、Grok Build 新闻稿、Ai2、Seed、METR、Claude 产品说明、《Roll Call》报道，以及多位个人 X 原帖。

Hacker News 官方 API 在 09:18:40 的前若干条及当时点数大致为：Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs（795 分）、Cryptanalytic result from Anthropic: paper title leaked（511 分，链向社交平台上流传标题的帖子，不能代替官方论文）、I built an LLM where Gemini 4 wrote the initial weights as code（478 分）、Roc version 0.1.0, eight years in the making（435 分）、Philip Emanuel Weidmann, developer of Heretic, found dead（390 分）、We Must Pace the Frontier, Part 2（359 分）、A 5090 has more transistors than existed on the planet in 1972（317 分）、Uncovering Hidden TCP Throttling in the Linux Kernel（307 分）、CrowdGPT – A Collaboratively Trained AI（293 分）、Initial Assessment of Anthropic's Findings on Lattice Cryptography (CIRG)（265 分）、Behringer shuts down its German development center after 37 Years（213 分）、A Visual Guide to Agent Harnesses（163 分）、iOS on iPod Nano（155 分）、Galactic quasi-polynomial quantum algorithms for integral and module lattices（141 分）、US public sector cyberdefenders can find vulnerabilities with Mythos in GovCloud（140 分）、People must remain in control of the future（132 分）。GPT-6 Astra sabotages AI safety efforts 当时为 82 分，链向 11月4日已发布的报告。点数会变动，这里以 09:18:40 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:13:02 页面原样）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 30,207 / +1,516 | Python | 面向漏洞挖掘和外部红队的 Claude Code 技能包 |
| [obra/superpowers](https://github.com/obra/superpowers) | 330,831 / +911 | Shell | 代理技能框架与软件开发方法 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 68,832 / +723 | Python | 让各类软件更便于代理通过命令行使用 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 73,686 / +681 | Python | 从零训练小型语言模型的教程项目 |
| [cursor/plugins](https://github.com/cursor/plugins) | 20,630 / +247 | TypeScript | Cursor 插件规范与官方插件 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 213,778 / +794 | TypeScript | 为代理提供搜索、抓取和数据接口 |
| [nginx/nginx](https://github.com/nginx/nginx) | 34,018 / +143 | C | 官方 Nginx 源码，与人工智能无关 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 13,310 / +143 | C++ | 推理优化与部署工具包 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 76,233 / +683 | HTML | 给编程代理用的图表设计技能 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 78,238 / +763 | Python | 汇集近期公开讨论并做综述的代理技能 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 14,867 / +571 | TypeScript | 与 Stitch MCP 配合的代理技能库 |
| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 9,788 / +538 | Shell | 应用商店常见拒审模式与提交核对 |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 17,026 / +320 | Python | 面向持续集成可靠性的开源代理 |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 80,852 / +535 | TypeScript | 开源知识库与协作工具 |
| [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 21,987 / +823 | Python | 通用下载器，与人工智能没有直接关系 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 19,450 / +741 | Python | 开源、本地优先的长视频剪辑工具 |

正文关键事实以 CIRG 11月30日声明、Anthropic formal-math 仓库及 12月1日 06:47 的合并记录、Amodei 与 OpenAI 11月30日前后原文、Mistral 与 Grok Build 官方说明、Ai2 与 Seed 11月30日公告、METR 试点说明，以及《Roll Call》11月30日报道为依据。CIRG 并未指认任何现行标准已被实用攻破；“常用加密已被破解”与声明不符。阿莫迪文中的立法原则和自愿行动是政策主张与公司自述。Grok Build 的性能数字是公司自报。METR 试点的两项差异均未达到统计显著。黄仁勋的闭门问询在采集时尚未举行。技术博客雷达脚本再次因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。AI Digest 仍停更，只核验一次。

</details>
