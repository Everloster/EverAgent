---
title: "AI 行业日报 · 2026-11-30"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-11-30"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年11月30日

今天先看三件事。

- 21 位密码学家在官网组建了独立的 Cryptography Incident Review Group（CIRG），说明职责是审阅密码分析进展，并就如何披露破译、通知受影响方和规划抗风险方案提供建议。官网目前只写“即将发表声明”，没有点名任何已被攻破的实用加密系统。Anthropic 软件工程师 Steve Weis 分享了该网站，随后澄清这不是 Anthropic 的团队，他的帖子也不应被当成发布预告。社交平台上关于人工智能实验室已破解常用加密的说法，目前没有公开、可复核的实证。

- 《The Verge》11月29日 21:43（协调世界时，北京时间 11月30日 05:43）报道，英伟达首席执行官黄仁勋将于本周二（12月1日）接受三个众议院委员会的闭门问询，周四（12月3日）再出席参议院银行委员会的公开听证；英伟达总法律顾问 Tim Teter 则定于周三参加众议院相关委员会的闭门会议。报道写，议员预计会追问芯片是否经中间商流入中国，以及他与被指为间谍的 Alice Huang 的关系。这些安排来自新闻报道，听证尚未举行。

- 开发者 mascarenhas 在 11月26日提交的 GitHub 议题中写，Antigravity CLI 从 1.5.16 升到 1.5.17 后，使用 `agy acp --agent` 运行自定义代理时，Gemini 每周和 5 小时配额的消耗约为默认代理的 4.00 倍；不加 `--agent` 时两个版本的配额消耗相同。该仓库协作者 yaoshengzhe 于 11月27日关闭议题并写道：这是有意设计，不是回归错误；自定义代理及其子代理按更高费率计配额，默认和内置代理不变。这条回复确认了“更高费率”，但没有写明倍率就是 4 倍。该议题在 11月29日登上 Hacker News 首页。

## 21 位密码学家成立独立审阅组 CIRG，官网尚未指认任何实用破译

[CIRG 官网](https://cirg.org/)列出 21 名成员，包括斯坦福大学的 Dan Boneh、约翰霍普金斯大学的 Matthew Green，以及麻省理工学院的 Yael Tauman Kalai、Vinod Vaikuntanathan 和 Ryan Williams 等。官网自我定位是“旨在审阅并协助应对密码分析进展的密码学家团体”，并写明：“我们建议如何披露破译、与受影响方沟通，以及规划密码系统的韧性。”[The Block 11月29日 14:53（美国东部时间，北京时间 11月30日 03:53）的报道](https://www.theblock.co/news/ecosystems/2026-11-29-leading-cryptography-researchers-launch-group-for-disclosing-cryptographic-breaks-447622)称，成员以个人身份参与，独立于雇主。

官网“声明”一栏目前只有 “Forthcoming statement”，没有发布日期，也没有点名任何已被攻破的算法或系统。

这一网站在 11月29日引起广泛讨论，是因为 Anthropic 软件工程师、个人账号关注密码学与安全的 Steve Weis，于当天 16:29（北京时间）发帖分享了链接。他在 11月30日 00:25 的[后续原帖](https://x.com/sweis/status/2127076530337747130)中写：这是一个独立的密码学审阅组，不是 Anthropic 的团队；他的帖子不应被当成任何发布预告或有意含糊的暗示，他认同该组目标并分享了链接，本应补上这一背景。

[CoinDesk 11月29日 13:27（东部时间，北京时间 11月30日 02:27）的报道](https://www.coindesk.com/tech/2026/11/29/top-cryptographers-form-review-group-as-rumors-swirl-over-ai-breakthroughs-in-encryption)引述 Vaikuntanathan 周日在 X 上的帖子：近期社交平台上关于人工智能实验室破解密码学的猜测“有的被夸大，有的完全是错的”；他呼吁用先进模型先于攻击者检验现有系统，并写下“在方案 A 失效之前，先准备好方案 B 和方案 C”。本文没有直接打开该原帖，相关措辞以 CoinDesk 的引述为准。CoinDesk 还写，没有人公开证明人工智能已破解广泛使用的 RSA，或保护主要区块链的数字签名；并指出比特币不使用 RSA，仅因数分解上的进展本身不足以破坏其交易签名。报道并转述 Coinbase 的表态：没有发现对数字资产加密构成直接威胁的证据。

Hacker News 同期有一条标题为 “Anthropic has made a major breakthrough in theoretical cryptanalysis” 的帖子，链向评论者 Andrew Curran 的长帖。Curran 把 CIRG 的出现、一场据称为 11月17日在 MIT CSAIL 举行的闭门研讨会，以及尚未发表的声明联系起来，并写这是他的判断和预期。这些不是 Anthropic 或 CIRG 的官方说明。Anthropic 此前关于用 Claude Mythos Preview 改进攻击后量子候选方案 HAWK、以及削弱轮数减少的 AES 变体的[研究博文](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)署期为 2026年7月28日，对应预印本在 IACR ePrint 的收件记录为 8月3日，不在本期 24–48 小时窗口内，不能当成今天的新突破。

在 CIRG 发表声明、或实验室发布可复核的新结果之前，不能把“常用加密已被人工智能破解”写成事实。

## 黄仁勋将于本周接受美国国会闭门问询和公开听证

[《The Verge》11月29日 21:43（协调世界时，北京时间 11月30日 05:43）的报道](https://www.theverge.com/ai-artificial-intelligence/1046023/jensen-huang-scheduled-to-testify-before-congress-this-week)写，英伟达首席执行官黄仁勋本周将在国会两院作证。周二（12月1日），包括情报和外交事务委员会在内的三个众议院委员会将对他进行闭门问询；周四（12月3日），他将出席参议院银行委员会的公开听证。英伟达总法律顾问 Tim Teter 则定于周三，参加众议院相关委员会的闭门会议。

报道写，议员预计会高强度追问他与被指为间谍的 Alice Huang 的关系，以及公司向中间商出售的芯片是否被走私到中国。报道还提到，部分民主党人和参议院少数党领袖 Chuck Schumer 已表示不会就此罢手，也有共和党人对黄仁勋重返首席执行官职位、以及据称来自特朗普的复职压力表示怀疑。这些都是对即将举行的听证和已有政治表态的新闻叙述，不是听证记录或调查结论。

黄仁勋此前的去职与复任、以及相关调查，已在[11月13日](./ai-news-daily-2026-11-13.md)、[11月16日](./ai-news-daily-2026-11-16.md)和[11月24日](./ai-news-daily-2026-11-24.md)日报写过。本期只补充上述日程。

## Antigravity CLI 自定义代理被测得配额消耗约 4 倍，仓库协作者称这是有意设计

开发者 mascarenhas 在 11月26日向 [google-antigravity/antigravity-cli 仓库提交第 1890 号议题](https://github.com/google-antigravity/antigravity-cli/issues/1890)，标题写：`agy acp --agent` 在 1.5.17 中每单位 token 消耗的 Gemini 配额，是 1.5.16 的 4 倍。作者称，在相同的自定义代理、模型和提示下，1.5.17 对每周配额和 5 小时配额的消耗都是 1.5.16 的恰好 4.00 倍；若不用 `--agent`、只运行默认代理，两个版本的每 token 配额消耗相同。作者还写，1.5.17 的发布说明没有提到自定义代理有 4 倍倍率。

该仓库协作者 yaoshengzhe 在 11月27日 21:40（协调世界时，北京时间 11月28日 05:40）回复并关闭了议题，写道：这是有意设计，不是回归错误。由自定义代理运行的对话——包括 `.agents/agents/*`、插件代理及其子代理——按自定义代理请求计费，配额消耗高于默认代理；默认代理和内置代理没有变化。若要按标准费率使用，不要加 `--agent`，而把说明放进 `AGENTS.md`、`GEMINI.md` 或技能里。

这条回复确认了更高费率，但没有复述“恰好 4.00 倍”这一测量结果。议题在关闭后仍有用户讨论披露是否充分，页面最后更新时间为 11月30日 01:01（协调世界时，北京时间 09:01）。Hacker News 在 11月29日 18:46（北京时间）出现该议题链接，采集时仍在热门列表中。这是产品计费规则之争，不是一次模型能力发布。

## 《科学美国人》报道业余研究者借助 Claude 找到矮行星候选体，原博文署期为 11月11日

《科学美国人》在 11月29日报道，软件工程师 Joshua Wolk、Luke Farritor 与人工智能研究者 Will DePue，借助 Anthropic 的 Claude 编写搜索代码，在薇拉·鲁宾天文台 2025 年 4 月至 5 月调试期的公开数据里，找到一颗海王星外天体，其大小可能接近矮行星的边缘。鲁宾太阳系运行团队负责人、华盛顿大学天文学家 Mario Jurić 检查了图像，并用鲁宾的核验系统处理了他们的数据，认为这颗新找到的海王星外天体很可能是真实的。

[Wolk 的博文](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate)署期为 2026年11月11日，不在本期主要窗口内；11月29日的报道和 11月30日 Hacker News 首页上的讨论，是对这篇已有记录的新关注。文中写，他们先在鲁宾 2025 年数据里看到迹象，随后用 Claude Fable 5.2 发现轨道代码中的一处缺陷；修复后，在约 500 亿条与 2025 年观测相符的轨道中检验更早的公开图像，得到一条命中。对象出现在 2013 年至 2019 年的 13 张存档图像中，与鲁宾观测合在一起约有 12 年轨迹，一条轨道可使所有位置拟合到 0.08 角秒以内。

按文中基于反照率的估计，直径约 590 公里，较可能的范围是 462 至 707 公里，也可能超过 1000 公里。形状尚未确定，因此只是矮行星的临界候选，还没有国际天文学联合会的正式认定，也尚未命名。作者写，该对象已提交小行星中心。哈佛大学天文学家 Matthew Holman 对《科学美国人》表示，同一片星空里，他领导的专业团队不久前已用传统算法找到另一颗矮行星候选体；他认为 Claude 很可能调用了包括他自己编写的开源工具在内的既有方法。不能把这次发现写成“第一颗由人工智能发现的矮行星”，也不能省略原博文的日期。

## 流传的“9.74 亿美元芯片与服务器合计”并非司法部公布的总数

Hacker News 上有一条标题为 “Four federal cases trace $974M in Nvidia chips and servers to China” 的帖子，采集时仍在热门列表中。[The Sharp Brief 11月29日的核对](https://getsharpbrief.com/articles/doj-974-million-four-cases-3-89-wires-vs-510-servers-no-total-published.html)写，四起联邦案件本身是真实的，但没有任何一份司法部新闻稿给出 9.74 亿美元这一合计，也没有把四案写成同一单位下的总数。该文还原的加法是 389 万美元、1.60 亿美元、5.10 亿美元与 3.00 亿美元相加，得到 9.7389 亿美元；这四笔分别是电汇、GPU 估值和两笔服务器估值，单位并不相同。文中还指出，其中一起案件另有约 25 亿美元的服务器采购数字未被计入，替换进去会得到完全不同的合计。因此，不能把 9.74 亿美元写成司法部发布的官方总额。

该文还写，四案共有 11 人被起诉，其中两人已认罪，其余人仍在抗辩；起诉书中的指控在法院判决前仍是指控。这与黄仁勋本周可能被问到的出口管制问题相关，但不能把一个自行加总的数字，当成听证将要使用的官方事实。

## 热榜上，漏洞挖掘技能包仍是当天增量最高

[GitHub 热榜](https://github.com/trending)在北京时间 11月30日约 09:13 采集，当时页面列出 16 个仓库，数字为当时所示。上榜只表示关注，不是当天发布。

[elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) 当天约增加 1,221，总星约 28,616，增量仍最高，已连续多日领先。[obra/superpowers](https://github.com/obra/superpowers) 约增加 826，总星约 329,899，为当天增量第二。[mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) 约增加 715，总星约 9,193。[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) 约增加 655，总星约 212,982。[HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) 约增加 622，总星约 68,182。[XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) 约增加 614，总星约 21,131，与人工智能没有直接关系，但当天增量仍靠前。其余条目和全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或行业人士的个人原帖。时间均为北京时间。以下是个人观点或个人评论，不是已核验的事实。

Steve Weis 是 Anthropic 的软件工程师，个人简介写明关注密码学、安全和机器学习。他在 11月30日 00:25 的[原帖](https://x.com/sweis/status/2127076530337747130)中，引用自己前一日分享 CIRG 网站的帖子并澄清：这是一个独立的密码学审阅组，不是 Anthropic 的团队；他的发帖不应被当成发布预告或有意含糊的暗示。这是他本人对一次转发的说明，不能代替 CIRG 或 Anthropic 的正式声明。

François Chollet 是 Keras 和 ARC-AGI 的创建者，也是 NDEA 与 ARC Prize 的联合创始人。他在 11月29日 22:00 的[原帖](https://x.com/fchollet/status/2127040033287008473)中批评一种流传的对比：有人把 1880 年至 1900 年说成只解决了“一道”数学题，再拿来和 2026 年解决的约 150 道题目相比。他写，那二十年大约解决了 20 至 40 个重大未解问题，并发表了约 3 万至 5 万个各类证明；他列举了圆周求方（π 的超越性）、素数定理等例子，并认为把 2026 年的数字说成“150 道未解问题”时，其中约九成是较次要的 Erdős 问题，若按同一标准，任何一年都该有成千上万道“未解问题”被解决。这些历史统计是他的个人估计，帖子没有给出文献出处，不能当成已核验的史学数字。

Simon Willison 是 Datasette 的创建者、Django 的共同创建者，也是 Python 软件基金会董事会成员。他在 11月29日 01:48 的[原帖](https://x.com/simonw/status/2126735062469370191)中写，他认为由代码驱动的人工智能插图，比专用图像模型生成的图片更有用；他曾以为 Anthropic 在产品上缺少与 Nano Banana 或 ChatGPT Images 对等的能力，但现在认为这一缺口已经补上，因为其文本输出模型在通过代码做设计上已经变得很强。这是他的使用体验和产品判断，不是一项对照评测。

## 简讯

AI Digest 中文版仍显示停更于 2026年10月23日，本期只核验一次，未重试。AIHOT 11月30日页的标题是“今日安静，无大事发生”，页面写采集窗口为北京时间 11月29日 08:00 至 11月30日 08:00；本期仍按独立检索核对了上述条目，不把“无大事”理解成当天没有任何可核新闻。

OpenAI 反诉苹果、MiniMax 内部逆向评估、带隐藏恶意程序的 GGUF 模型，以及围绕 Claude 是否“搞破坏”的争议，已在[11月29日](./ai-news-daily-2026-11-29.md)及更早日报写过，本期不再当作新消息重写。

Purdue 大学与石溪大学作者的预印本 [TrojanMaxxing](https://arxiv.org/abs/2611.27425) 在 arXiv 的提交记录为 2026年11月20日 10:25:22（协调世界时），超出本期 48 小时窗口。文中称，可用 Claude Opus 5.5 和 Mythos 5.2 等代理，在无需梯度训练的情况下，直接编辑视觉语言模型的权重并植入视觉后门；这是作者自报，11月30日出现在 Hacker News 上不等于当天发表。Sber 的 GigaChat 4 公开权重和 Google DeepMind 面向 Antigravity 的 Mass Spec Skills，公开署期分别为 11月26日和 11月25日，同样超出窗口，本期不展开。部分中文媒体 11月29日报道优必选发布工业人形机器人 Walker S3，但优必选官网产品页在采集时仍列到 Walker S2，本文未核到官方发布稿，不把第三方转述中的规格写成已确认事实。

本机用于检索厂商技术博客近两日更新的 `radar.py` 在 09:15:22 因能力选择失败而中断，本期没有据此增补技术博客条目，也未把这次失败写成“近两日无更新”。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 11月30日页在 09:15:16 至 09:15:18 读取，HTTP 200，页面标题为“今日安静，无大事发生”，结构化数据中的发布时间为 2026-11-30T00:00:18.808Z（即北京时间 08:00:18），与“每天 08:00 出刊”相符；与前一日不同，当天页未见“第 N 期”编号。GitHub 热榜页面 HTML 在 09:13:33 至 09:13:34 读取，HTTP 200，热榜数字以 09:13:34 的页面为准。Hacker News 首页较早读取，官方 API 条目分数在 09:15:18 至 09:15:22 核对。AI Digest 中文版约在 09:12 读取。随后在 09:14 至 09:19 核对 CIRG 官网、CoinDesk 与 The Block 报道、Anthropic 7月研究博文与 IACR ePrint 收件记录、《The Verge》报道、Antigravity 议题与协作者回复、Wolk 博文与《科学美国人》报道、arXiv 预印本页面、The Sharp Brief 核对，以及多位个人 X 原帖。

Hacker News 官方 API 在 09:15:22 的前若干条及当时点数大致为：Why I can't sell you a €1 email inbox（656 分）、Google Antigravity ACP using "custom-agent" consumes 4x quota per token（593 分，链向上述议题）、If you want failover to work well, use it often（286 分）、Four federal cases trace $974M in Nvidia chips and servers to China（214 分；合计数字并不是司法部发布的总数）、Banned from Google?（205 分）、Borland's DOS compilers, rebuilt from their own binaries（193 分）、TrojanMaxxing: One-shotting VLM backdoors with weight-space programming（188 分，预印本提交于 11月20日）、Nearly 2B credentials exposed in a publicly accessible database（187 分）、Anthropic has made a major breakthrough in theoretical cryptanalysis（158 分，链向 Andrew Curran 的长帖，不是官方公告）、Underrated reasons to be thankful VI（134 分）。Claude and I found a dwarf planet candidate 当时为 70 分，链向 Wolk 11月11日博文，出现在同期热门列表前部。点数会变动，这里以 09:15:22 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:13:34 页面原样）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 28,616 / +1,221 | Python | 面向漏洞挖掘和外部红队的 Claude Code 技能包 |
| [obra/superpowers](https://github.com/obra/superpowers) | 329,899 / +826 | Shell | 代理技能框架与软件开发方法 |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 68,182 / +622 | Python | 让各类软件更便于代理通过命令行使用 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 72,987 / +353 | Python | 从零训练小型语言模型的教程项目 |
| [cursor/plugins](https://github.com/cursor/plugins) | 20,384 / +175 | TypeScript | Cursor 插件规范与官方插件 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 212,982 / +655 | TypeScript | 为代理提供搜索、抓取和数据接口 |
| [nginx/nginx](https://github.com/nginx/nginx) | 33,875 / +94 | C | 官方 Nginx 源码，与人工智能无关 |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 13,165 / +101 | C++ | 推理优化与部署工具包 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 75,501 / +530 | HTML | 给编程代理用的图表设计技能 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 77,488 / +552 | Python | 汇集近期公开讨论并做综述的代理技能 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 14,311 / +332 | TypeScript | 与 Stitch MCP 配合的代理技能库 |
| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 9,193 / +715 | Shell | 应用商店常见拒审模式与提交前检查 |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 16,715 / +309 | Python | 面向持续集成可靠性的开源代理 |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 80,365 / +458 | TypeScript | 开源知识库 |
| [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 21,131 / +614 | Python | 下载器，与人工智能没有直接关系 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 18,656 / +557 | Python | 开源人工智能视频剪辑工具 |

来源覆盖：已读 AIHOT 11月30日页（每天 08:00 出刊，当天页写“今日安静，无大事发生”）、Hacker News 首页与官方 API、GitHub 热榜（北京时间 11月30日 09:13:34 的页面 HTML）和多位个人 X 原帖。AI Digest 中文版页面仍显示停更于 2026-10-23，只查一次，未重试。正文关键事实以 CIRG 官网、CoinDesk 与 The Block 11月29日报道、Weis 的 X 原帖、《The Verge》11月29日报道、Antigravity CLI 第 1890 号议题及协作者回复、Wolk 11月11日博文与《科学美国人》11月29日报道、以及 The Sharp Brief 11月29日的数字核验为依据。CIRG 尚未发表声明，也未指认任何实用破译；关于人工智能已破解常用加密的说法目前没有公开实证，评论者的推断不能当成实验室公告。黄仁勋听证日程来自《The Verge》的报道，听证尚未举行。Antigravity 的 4.00 倍是议题作者的测量，协作者确认存在更高费率，但未在回复中写出倍率。矮行星候选体的发现记录署期为 11月11日，尚未获得正式认定，直径是基于反照率的估计。9.74 亿美元不是司法部发布的合计。技术博客雷达脚本因能力选择失败未能完成，本期未把它的中断解释成“无新文章”。

</details>
