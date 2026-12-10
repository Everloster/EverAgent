---
title: "AI 行业日报 · 2026-12-10"
domain: "web-surfing"
report_type: "daily_summary"
status: "in_progress"
updated_on: "2026-12-10"
quality_schema: "report-v2"
quality_tier: "standard"
semantic_tags: ["ai_news", "daily"]
source_url: "https://aihot.news/daily"
---
# AI 日报 · 2026年12月10日

今天先看三件事。

- Google 首席执行官 Sundar Pichai 12月9日在官方博客[宣布](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)，面向企业的 Gemini agent 从当日起在网页和移动端分阶段向全球扩展，并接入 Google Workspace。预览中的“minis”是可处理入职、周报等重复工作的协作智能体。这是分阶段推出，不是当天对所有客户同时开放。

- 美国司法部12月8日公布一份[替代起诉书](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)，新增指控 Shuwei “Sam” Shao 与 Yih-Shyan “Wally” Liaw、Ruei-Tsang “Steven” Chang 等人合谋，把集成英伟达技术的高性能服务器转移到中国，其中包括为 Megaspeed 及其客户所做的转移。Ars Technica 12月9日的[报道](https://arstechnica.com/tech-policy/2026/12/unsealed-texts-show-alice-huangs-alleged-role-in-smuggling-nvidia-chips-to-china/)写，解封短信显示 Alice Huang 疑似充当加快交付的中间人，但她和 Megaspeed 都没有被列为被告。这些是检方指控，案件尚未裁决。

- OpenAI 12月9日发布[研究说明](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)，根据 2026 年 7 月 ChatGPT 和 Codex 的真实请求估算单次查询的水电消耗。典型查询用电中位数为 0.33 瓦时，数据中心用水中位数为 0.002 毫升。OpenAI 写明，样本只覆盖其推理容量的四分之一略多，标题数字不含训练、接口流量、建设数据中心和制造芯片。

## Google 宣布 Gemini agent for business 分阶段全球扩展，接入 Workspace 并预览 minis

Pichai 署名的 Google 官方博客页面署期为 12月9日。文章回顾，10 月推出的 Gemini agent for business 是一个面向工作的通用智能体：用户给出目标，它结合企业上下文，回答问题、处理知识工作、生成图像和媒体，并编写和运行代码。Google 称当时先从大型企业开始，是为了满足安全、治理、隐私和控制要求；从当天起，访问范围开始向全球扩展。

博客写，Gemini agent 今天进入 Google Workspace，包括 Gmail 的 AI Inbox，一次点击可以启动起草回复、把数据写入 Sheets 或协调日程等多步工作，并连接 Jira、Microsoft 365、Salesforce、ServiceNow 和 Slack 等。它也写，智能体可以直接连接 BigQuery、业务应用和其他云上的公司数据。预览中，团队可以用自然语言查询 Databricks 和 Snowflake。这些接入和效果描述来自 Google。

“minis”在预览中推出，分为个人和团队两种。博客举例可用于入职、每周销售管道报告或发布准备，无需编写自定义代码。管理员今天可以选择在 Gemini 4 系列之外加入 Anthropic 的 Claude Opus 5.5 和 Claude Sonnet 5.5；OpenAI 模型将于下周以预览形式进入 Gemini agent。Google Cloud 博客同日的[文章](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)由 Google Cloud 首席执行官 Thomas Kurian 署名，写明从 12月9日开始分阶段全球推出，现有客户会在随后数周陆续看到。

## 美国司法部公布替代起诉书，新增指控一人参与把含英伟达技术的服务器转移到中国

司法部新闻稿署期为 2026年12月8日，星期二。稿件写，当天解封的替代起诉书指控 Shuwei “Sam” Shao 与 Yih-Shyan “Wally” Liaw、Ruei-Tsang “Steven” Chang 等人合谋，违反美国出口管制，把集成英伟达技术的高性能计算机服务器转移到中国。Liaw 和 Chang 已在 2026 年 3 月于纽约南区被起诉。因此，这不是该案的第一份起诉，而是新增一名被告的替代起诉书。

新闻稿写，Liaw 是 71 岁的美国公民，正在候审；Chang 是 53 岁的台湾公民，Shao 是 52 岁的中国公民，两人均在逃。司法部长 Todd Blanche 称，据指控，Shao 协调把英伟达 GPU 运往中国，并用自己的公司作掩护，隐瞒这些服务器订单是代表 Megaspeed 和中国客户下的。纽约南区联邦检察官 Jamie McDonald 称，这些服务器是为包括与中国军方有联系的客户在内的买家转移的。稿件还写，Liaw 和 Chang 此前被指控参与转移价值约 25 亿美元、集成英伟达 GPU 的服务器。

Ars Technica 12月9日的报道署名为 Ashley Belanger，页面时间为美东 12月9日下午 4:15。报道写，解封的短信显示 Alice Huang 疑似充当加快交付的关键中间人；她没有被列为被告，Megaspeed 也没有被列为被告。报道还引述该案联邦检察官对 ABC News 的说法：目前没有证据表明英伟达或其首席执行官黄仁勋参与了这一计划。这些都是指控和媒体转述，不是法院认定。

## OpenAI 发布单次查询水电消耗估算：典型查询用电 0.33 瓦时，样本不含训练

OpenAI 的说明页面署期为 12月9日。它解释，不同研究数字相差很大，是因为有的只统计数据中心运行和冷却的直接用水用电，有的还计入发电所消耗的水，而且假设、地点和能源来源不同。OpenAI 称，这是它所知第一个同时报告数据中心用水和发电用水的行业研究，依据是 2026 年 7 月的真实请求和承接这些请求的数据中心记录。

用电方面：中位数 0.33 瓦时，平均值 2.9 瓦时，第 90 百分位 2.7 瓦时。数据中心用水：中位数 0.002 毫升，平均值 0.97 毫升。仅美国站点的发电用水：中位数 0.91 毫升，平均值 11 毫升。OpenAI 说明，一次查询包括回答它所需的多步、搜索、图像和音频，以及冷却和备用设备；各个中位数是分开计算的，不能相加。平均值高于第 90 百分位，是因为少数很长的任务把平均值抬高了。

限制写在同一页：数据只覆盖推理容量的四分之一略多；发电用水和排放只统计美国站点；排放按当地电网计算，不含清洁能源采购；这是单月快照。标题数字不含训练。文中举例，一个近期旗舰模型的预训练目前折合约每查询 2.43 瓦时，这一数字会随服务次数增加而下降。OpenAI 还称，3 月至 7 月平均每查询用电下降 27%，数据中心平均用水下降 49%，但总用量仍可能随使用增加而上升。这些是公司自报。

## Midjourney 将社区切换到 V9：更长提示词、4K 放大和输入时的实时预览

Midjourney 官方更新页 12月9日的[公告](https://www.midjourney.com/updates)写，当天把整个社区切换到下一代 V9 图像模型，并同时更新网站。公告称 V9 比以往模型更细腻，能理解更长、更复杂的提示词，支持排版文字、段落长度的文字和简单示意图；另有面向更难任务的 thinking mode，以及一个新的编辑模型。

官方版本文档[Version](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)写，V9 于 2026年12月9日成为默认版本，提示词最长可达 V8.2 的四倍。文档还写，新的 4K 放大器取代原先的 2K 放大器，把标清图放大四倍、高清图放大两倍，都到 4096 像素。公告称网站提示栏可以在输入时给出实时预览，并新增文件夹和共享工作区；用户可以随时切回 V8.2，或使用 legacy.midjourney.com 的旧界面。以上效果均为 Midjourney 自述，本期没有独立对照测试。

## Black Forest Labs 发布 FLUX 3.1 Video，可在一次请求中组合图片、片段和音频

Black Forest Labs 的[发布页](https://bfl.ai/blog/flux-3-1-video)介绍 FLUX 3.1 Video，称它可以把已有的图片、视频片段和音频做成带声音的视频，并在镜头之间保持角色和产品的一致性。页面写，一次请求可以组合多张图片、视频片段和音频，也可以用一段视频加多张图片。公司称，它在 Design Arena 的两个参考图生视频榜单上首次上榜即列第一；按 5 秒 720p、两张参考图计，生成时间为 28.1 秒，比所比较模型的平均生成时间快 2.4 倍以上。页面注明榜单数据来自 Design Arena，日期为 2026年12月9日，质量设置为该模型的 quality 档。

页面还写，企业可以授权使用 FLUX 权重，并在自己的数据、知识产权或风格上微调。已知限制包括很长的视频、参考很多的提示词，以及部分电影感或动作场面。排名和速度都是厂商根据第三方榜单作出的表述，本期没有复测。

## 热榜简述

GitHub 热榜以 09:19 读取的页面为准，响应头日期为北京时间 09:19:21，当日页面解析到 12 个仓库条目，少于昨日记录的 21 条，这里按实际解析到的条目记录。[magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) 当天增加 1,598，总星 14,848，页面说明是把模型分布在显卡、内存和固态硬盘上运行的开源推理引擎。[hindsightai/hindsight](https://github.com/hindsightai/hindsight) 当天增加 1,573，总星 68,372，页面说明是会学习的智能体记忆。Hacker News 官方 API 在 09:19:53 的前列中，与人工智能相关的包括 Soghoian 关于后量子加密选择的文章（709 分）、Weight Space Labs 的 Theta（478 分），以及音乐出版商诉状所称阿莫迪批准从 LibGen 下载图书（605 分）。全表放在文末。

## X上顶尖AI大佬最近都说了什么

本期精选三位研究者或开发者的个人原帖。时间均为北京时间。以下是个人观点或个人经验分享，不是已核验的事实。

Ethan Mollick 是沃顿商学院教授，研究人工智能，X 账号为 @emollick。他在 12月10日 04:40 的[原帖](https://x.com/emollick/status/2130764603239870561)中介绍 @danshapiro 发现的一种失败模式，称为“搜索夹带”（search smuggling）：做研究的模型会把自身对答案的信念写进正在进行的搜索，从而返回支持这一观点的偏颇结果。这是他对他人发现的转述和个人判断，本期没有核对被引用的原始实验。

Nathan Lambert 是开放模型研究者，创办并负责 Trillium Labs，此前在 Ai2 共同领导 Olmo 项目，X 账号为 @natolambert。他在 12月10日 02:02 的[原帖](https://x.com/natolambert/status/2130724775253455011)中写，人工智能被滥用的责任几乎应当落在提供推理服务的一方；若把责任放在模型层，几乎一定会在无意中伤害开放权重。他主张无论开放还是闭源，都由提供服务的公司或个人负责监控、防护和访问控制。帖中引用的是一份美国 SAFE AI Act 草案讨论。这是他的政策观点。

Simon Willison 是 Datasette 的作者、Django 的共同作者，X 账号为 @simonw。他在 12月10日 09:05 的[原帖](https://x.com/simonw/status/2130831125681693005)中写，Qwen 3.5 4B 和 Qwen 4 35B-A3B 都可以作为本地模型驱动 Datasette Agent，两者都能较好处理 SQL，较大的 35B 还能构建自定义的 JavaScript 仪表盘。视频还介绍了用于运行本地模型的 datasette-llama-server 插件。这是他的使用经验。

## 简讯

Cloudflare 博客 12月9日发布 Dan Jones 署名的[文章](https://blog.cloudflare.com/new-security-audit-skill/)，宣布开源新版 security-audit-skill。文章称，它把审计编排从主要依靠提示词，改成更像用代码约束流程的 harness，并且不需要专用的网络安全模型。在 10 个自家仓库、修复前的代码上盲测，一次运行找到其中 7 个已知漏洞，找到第 8 个的关键部分，漏掉 2 个；漏掉的两个都在它没有阅读的第三方库代码中。同代码跑两次，对已找到的已知漏洞约有 90% 一致，所测开源工具中一致性次高的约 50%。这些是 Cloudflare 自报。

Weight Space Labs 与圣加仑大学的页面署期为 12月8日，介绍 [Theta](https://weightspacelabs.ai/theta/)，称它是直接在神经网络权重上训练的基础模型。页面写，Theta 有 30 亿参数，训练用了从 320 多万个 Hugging Face 开放权重模型中整理出的 5 万个模型。作者称它能把网络编码成潜空间表示，再解码回可用的权重。这些能力和“首个”的说法来自研究团队。Hacker News 上该条在采集时为 478 分。

Google 官方博客 12月9日的[文章](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)写，一项试点让 Google AI Ultra 订阅者获得单独的月度额度，在 Amp、Vercel 的 fx、Hermes Agent、omp、OpenClaw、OpenCode 和 Pi 中直接使用 Gemini 4 模型，试点持续到 2027 年 1 月 9 日。文章称该额度不影响 Antigravity、Gemini 应用或 AI Studio 中的现有用量上限。

Anthropic 的 Claude 资源页署期为 12月9日，介绍 [Explore](https://claude.com/resources/articles/explore-artifacts)：同事用 Claude 做出的 artifact 可以在团队的 Explore 页被找到，其他人可以直接使用，或通过“Make your own”得到私有副本再修改。Explore 在网页和桌面端为测试版，企业版默认关闭，公共页面在欧盟和英国不可用。

Hacker News 上有一条标题为“Dario Amodei approved torrenting 5M books from LibGen, lawsuit filings say”的讨论，采集时为 605 分。TorrentFreak 等 12月9日的报道称，音乐出版商在针对 Anthropic 的第三次修正起诉状中说，阿莫迪在证据开示中承认批准了从 LibGen 下载图书。这是原告在诉状中的说法，本期没有核对起诉状全文，也不是法院认定。

Soghoian 12月9日的[文章](https://soghoian.net/blog/internet-needs-new-locks/)讨论人工智能暴露出的加密弱点，并主张替换方案应选择经过公开审查的更强选项，而不是只采用国家安全局认可的算法。这是个人评论。Hacker News 上该条在采集时为 709 分。AI Digest 中文版仍为 10月23日停更说明。

<details>
<summary>其余数字、热榜全表和采集说明</summary>

采集时点均为中国时区 UTC+8。AIHOT 日报页在本次运行早些时候由网页读取接口取得，HTTP 200，标题为“AI 日报：今日 AI 新闻与人工智能最新消息（12月10日）”，页面写明第 233 期、收录 12月9日 08:00 至 12月10日 08:00，结构化数据中的发布时间为 2026-12-10T00:00:22.491Z（即北京时间 08:00:22）。随后用 curl 再取同一地址，返回 HTTP 403，正文是要求改用开放接口的说明，因此没有把 curl 结果当作当日页面。GitHub 热榜页面在 09:19:21 的响应头时间读取，解析到 12 条。Hacker News 官方 API 榜单在 09:19:53 核对前 30 条分数。AI Digest 中文版仍为 10月23日停更说明。随后核对 Google 的 Pichai 博客、司法部新闻稿、Ars Technica 报道、OpenAI 水电研究说明、Midjourney 更新页与版本文档、Black Forest Labs 发布页、Cloudflare 博客、Theta 页面、Claude Explore 页面、Google AI Ultra 试点文章，以及三位个人 X 原帖（经 X 连接器公共读取）。

Hacker News 官方 API 在 09:19:53 的前若干条及当时点数为：The internet needs new locks. Don't let NSA pick them（709 分）、Olo – A whole desktop for Linux, in the spirit of BeOS（196 分，与人工智能无直接关系）、Cisco Secure Email Gateway 相关安全公告（39 分）、Theta（478 分）、Dario Amodei approved torrenting 5M books from LibGen, lawsuit filings say（605 分）、Anthropic announces Explore（24 分）、Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges（304 分，已在[昨日日报](./ai-news-daily-2026-12-09.md)写过）、How much water and electricity does AI use?（160 分）、Google AI Ultra plan in eligible coding agents（65 分）、Why are we taking AI executives seriously?（727 分）。点数会变动，这里以 09:19:53 的官方 API 为准。

GitHub 热榜全表（总星 / 当天增加，均为 09:19 页面解析结果；当日解析到 12 条）：

| 仓库 | 总星 / 当天增加 | 语言 | 页面说明 |
| --- | --- | --- | --- |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | 14,848 / +1,598 | Rust | 把模型分布在显卡、内存和固态硬盘上运行的开源推理引擎 |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 9,971 / +601 | Python | 面向红队的自主攻击代理 |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 82,881 / +344 | Python | 本地运行和训练大模型与扩散模型的界面 |
| [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | 68,372 / +1,573 | Python | 会学习的智能体记忆 |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 83,814 / +465 | TypeScript | 智能体框架，可部署多智能体集群、协调自主工作流 |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 35,405 / +114 | JavaScript | 把工具输出挡在编程代理上下文窗口之外的本地插件 |
| [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored) | 6,354 / +504 | TypeScript | 桌面本地人工智能工作室：聊天、图像和视频生成及编程代理 |
| [langbot-app/LangBot](https://github.com/langbot-app/LangBot) | 20,634 / +265 | Python | 构建多平台智能机器人的平台 |
| [ethanplusai/sellbird](https://github.com/ethanplusai/sellbird) | 9,817 / +264 | Python | 基于 Claude 或 ChatGPT 套餐运行的开源外联平台 |
| [rancher/rancher](https://github.com/rancher/rancher) | 26,375 / +169 | Go | 容器管理平台，与人工智能无直接关系 |
| [XiaomingX/ai-money-maker-handbook](https://github.com/XiaomingX/ai-money-maker-handbook) | 9,722 / +232 | CSS | 人工智能副业项目合集 |
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | 79,229 / +202 | Java | 分布式搜索引擎，与人工智能无直接关系 |

正文关键事实以 Google 的 Pichai 博客、司法部新闻稿、OpenAI 水电研究说明、Midjourney 官方更新与版本文档、Black Forest Labs 发布页为依据；简讯以 Cloudflare 博客、Theta 页面、Google AI Ultra 试点文章和 Claude Explore 页面为依据。Alice Huang 中间人角色来自 Ars Technica 对解封短信的报道，她未被列为被告。起诉书内容是检方指控。Gemini agent、OpenAI 水电数字、Midjourney V9、FLUX 3.1 Video、Cloudflare 盲测和 Theta 的能力描述多为厂商或研究团队自报。LibGen 相关说法是原告在诉状中的主张。热榜数字以 GitHub 热榜页和 Hacker News 官方 API 的当时取值为准。AI Digest 仍停更，只核验一次。

</details>
