# 新一轮 20 个 AI 学习任务：goal 执行说明

执行目标：完成 **10 档不同播客各 1 期、10 个不同官方技术博客渠道各 1 篇，共 20 个独立学习任务、20 篇中文深度报告**。每篇由同一个专用 subagent 逐项 Review、修复实际问题并优化表达，主 Agent 验收后立即提交推送。本轮标识为 `20261216`，与上一轮分开保存。

选题核验日期：2026-12-16。按报告的 `source_url/source_urls` 精确查重，以下来源均未找到对应专题报告，三个固定清单也均标为“未做”。最终 10 个播客音频入口的只读 HEAD 检查均返回 HTTP 200；10 篇技术文章均通过 eacli source read 取得 HTTP 200 原文页面。这些检查只证明准备时的入口状态，不表示已完整下载音频、完成转写、精读论文或验证技术主张。选材兼顾技术深度、中文学习与可获取性，不限于最近一周。

## 可交给 goal 的执行要求

在当前 EverAgent 仓库中执行本文件全部任务。读取根 AGENTS.md、[报告工作流](../REPORT_WORKFLOW.md)、[协同说明](../AGENT_COLLABORATION.md)和[提交与公开安全](../PROTOCOL_COMMON.md)，按当前材料读取领域 AGENTS.md。用户已明确授权本轮使用一个 subagent Review 并修改优化，逐项提交推送；沿用这项授权，不重复确认。实际报告采用根级 everagent-report；播客按需采用 transcription、report-writing 和 episode_analysis；技术文章按内容选择一个适合的分析技能，不预加载全部模板。

1. **先查重并恢复本轮进度。** 使用 `docs/tasks/ai-learning-20-progress-20261216.md`，不存在则创建。保留上一轮 `ai-learning-20-goal.md`、`ai-learning-20-progress.md` 和用户已有改动。每行记录任务 ID、实际来源、阶段、报告路径、Review 结论及修订摘要、未解决问题与交付结果。已有本轮产物先核对并续做；已有报告缺独立 Review 时从 Review 阶段继续，已审查但未推送时从实际缺口继续。启动时若发现某来源已被其他任务学习，记录后换一个未学习来源，不能用上一轮报告抵扣本轮新任务。
2. **播客全期处理。** 在用户指定的转写设备上使用 eacli transcription 远端静默 worker。运行时从能力目录核对设备映射和可用性，不将设备名、账号或私有路径写进公开文件。按单集 URL、GUID 与官方音频匹配；语言分别用中文或英文，准确时长见下表。完成全期转写和忠实润色，抽查人名、术语、关键数字、开头、结尾、重复与语种切换。不能仅凭标题、shownotes 或短摘要标为完成。
3. **保存并恢复原操作。** 后台运行时保留原 request/job，只查询或恢复同一操作；回包丢失先找回，失败先读该操作的结构化错误，不能换 ID 盲目重发。控制转写并发，不堆积重任务；等待期间推进文章学习。所有读取、下载与转写静默执行，不打开浏览器 UI、系统 URL opener 或播放器。完整音频、转写、润色稿、网页与运行回执留在仓外私有位置；公开仅保留独立报告、来源、必要摘录与脱敏审计收据。
4. **每项独立报告。** 播客报告进入 `podcast-learning/reports/`，文章报告进入 `ai-learning/reports/knowledge_reports/`，按领域命名并保留真实来源与日期。正文先“概述”，再“取景框 f(x)”，围绕下面的研究问题解释机制、证据、反例和适用边界。作者主张、可核验事实、报告推断与未实测项分开。用关联一手论文、代码或文档复核决定结论的主张；关键数字保留单位、分母、模型/软件版本、硬件、数据和比较条件。可用轻量计算或小实验解释机制，不强制部署或训练大模型，不把设想写成复现，不靠固定字数、评分或章节数量制造深度。
5. **每篇交给同一个 Reviewer 审查并修改。** 在当前 runtime 的原生 subagent 入口创建一个专用 Reviewer，后续逐项复用，不为 20 篇各建一个 Agent，也不接管用户其他会话。模型沿用当前实际模型，不指定或切换其他模型。Reviewer 对发现的问题直接修改授权报告并核对修订后的内容，不能以建议代替可执行的修复；无需修改时说明已核对的依据，不为凑 Review 制造改动。主 Agent 保留研究、集成、验收与 Git 交付职责。
6. **逐项验收后立即提交推送。** 当前报告完成 Review 且主 Agent 验收通过后，回填对应固定清单与必要索引；只暂存本次相关文件，使用 `scripts/ecommit.sh` 提交，再用 `scripts/egit.sh push --remote origin --branch main --json` 普通推送，核对返回的远端 SHA。每篇按“写作 → Review 与修改 → 验收 → 提交 → 推送确认”完成闭环后，才开始下一篇报告的写作。不积累多篇待审稿或攒到最后批量提交；原始资料获取和转写可提前进行。
7. **保持单一写入者。** Reviewer 修改期间，主 Agent 只读取资料、检查转写或等待，不写同一 checkout 的其他文件，不执行暂存、提交或推送。Reviewer 回报并停止修改后，主 Agent 再验收和更新索引。推送尚未结束时，不执行会刷新 index 的 Git 命令。保留用户已有改动，不强推、不全量 add、不自动 stash/reset、不绕过身份或公开内容检查；本轮仅一个 Reviewer，不允许它再派子 Agent，不切模型，不改其他会话。
8. **持续推进并诚实记录失败。** 来源失败先读结构化错误，再尝试同一官方来源的 RSS、单集页、公开全文或已明确给出的备用入口。验证码、配额或限速不反复撞请求。确定不可获取或材料不足时，保留原来源和失败原因，沿用任务 ID 从固定清单换同主题的未学习材料，优先原节目/渠道，仍须保持 10 档不同播客和 10 个不同博客渠道。单项确有阻塞时先保存准确状态，确认 Reviewer 已结束该项写入，再推进其他可执行任务；不能跳过 Review 把阻塞项标为完成。设备不可用时推进文章，不能用 shownotes 代替全期学习。预算与目标状态遵守实际 goal 工具契约，阻塞不计作完成。

## 逐项 Review 与修订

主 Agent 完成当前报告初稿和必要的自行核对后，冻结写入，向同一个 Reviewer 发送该项任务。每次只交一篇，消息包含：任务 ID、研究问题、报告路径与当前版本、原文及关联一手来源、获授权可读的私有转写/润色稿位置、已知缺口、允许修改的文件和回报要求。每次以当前任务材料为准，不让上一项的结论或修订意见替代本项核对。私有定位信息只放原生任务消息或仓外恢复记录，不写进公开进度文件。

Reviewer 默认只写当前报告；必要时可修改本项专属的脱敏审计收据或轻量实验文件，须在任务消息中明确列出。固定清单、公共索引、其他报告、技能、配置及 Git 状态由主 Agent 管理。Reviewer 不提交、不推送，不创建额外评审文件或评分体系。

审查围绕本篇实际问题进行：

- 对照原始材料检查遗漏、误读、错误归因和过度外推；播客核对关键发言、术语、数字与引用位置，不能只检查转写哈希或 shownotes。
- 核对核心技术机制、公式、数字及比较条件，检查一手证据是否支持结论。未取得的来源或未执行的实验如实标明，不补造验证结果。
- 检查“概述”和“取景框 f(x)”是否各有作用，正文是否解释过程、依据、反例和边界。合并重复内容，补足缺失推理，直接修正不清楚的表达。
- 检查来源链接、元数据、公开内容边界与声明的一致性。保持作者原意和不确定程度，不为润色改变事实或拼接不同说话人的观点。

初稿使用 `status: in_progress` 并标明草稿。Reviewer 确认当前研究问题已回答、局限已说明且内容可通过时，在授权报告中更新 `status: completed`、实际修改日期并移除草稿标记，随后回读并计算包含最终元数据的文件哈希；需修订或缺必要证据时保持草稿状态。报告的 `completed` 仅表示写作完成，不表示主 Agent 已验收、已推送或整个 goal 已完成，这些结果分别记入进度表。

Reviewer 回读最终文件后，返回：**实际改动文件与修订摘要（无需改动时说明理由）、已核对的来源和检查结果、未解决问题、最终报告及其他本项审查产物的 SHA-256、Review 结论**。结论用“通过 / 需修订 / 缺原始证据”，只在已取得本项必要材料并核对最终版本时写“通过”。必要证据缺失须阻止通过；非核心未实测项可在报告中说明适用边界，不能冒充复现。材料不可读先回报；主 Agent 提供获授权可读的材料或修复缺口，再交同一个 Reviewer 继续，不能降级成主 Agent 自审冒充独立 Review。

主 Agent 对照 Reviewer 回报读取实际差异和最终报告，确认问题已修复、完成状态有依据、文件哈希一致、来源与本地链接有效，再更新清单和索引、提交推送。Review 后只要报告或本项已审查产物发生修改（包括元数据），就须交同一个 Reviewer 核对新的最终版本并更新哈希；纯进度或索引回填由主 Agent 核对即可。暂存前核对报告与审查版本一致，提交后核对提交中的文件；发现差异时保留现场，不把旧 Review 结论用于新版本。

Reviewer 运行中或回报丢失时，恢复原 subagent 和原任务；不要盲目新建重复 Reviewer。原 Reviewer 确认不可恢复时，保留已完成 Review 记录，确认它已停止写入后才创建一个替代 Reviewer，同时仍只有一个 Reviewer 在运行。不能把“已派审”“消息送达”或“Agent 已结束”当作通过。

本轮进度阶段使用“待读取 / 转写中 / 写作中 / Review 中 / 修订中 / 待提交 / 推送中 / 已推送 / 阻塞”。“已推送”须同时满足最终版本 Review 通过、主 Agent 验收、脚本提交和远端 SHA 确认；每项保留简短审查结论及实际修订摘要。当前提交的 SHA 可在后续进度更新中回填，不把待发生的推送提前写成成功；全部任务结束时同步 20 项报告的实际交付 SHA 与状态，再提交推送最终进度，最终进度提交自身的 SHA 在最终回复给出，无需写回同一提交。

提交已生成但推送失败时，保留该提交并读回 `origin/main`，按确认的远端状态恢复推送，不重复提交同一产物。推送结果未知或原操作仍在运行时只查询原操作和远端引用，不开始新的仓内写入；确认操作已结束后再按实际缺口恢复。Reviewer 不可用且无法恢复时，将该项标为“阻塞”并记录缺独立 Review，可继续其他材料的读取与转写；Review 机制恢复前不提交未审查报告，也不标记完成。

以下日期：播客统一为北京时间；博客采用官网明确给出的发布日期。日级日期缺失时如实保留月份。

## 播客任务 P01–P10

### P01 · Latent Space · Harbor：Agent 评测平台与 Terminal-Bench

- 单集：[How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest](https://latent.space/p/harbor)
- 日期：2026-12-16；语种：英文；准确时长：3395 秒（56 分 35 秒）。
- GUID：`01a27bac-5d03-711c-b979-513824f283c2`。
- 官方音频：[稳定转写入口](https://podcasts.beehiiv.com/3967c1f2-cb97-4eb0-a5c0-21a1d2579408/01a15fdf-0e93-7e1a-880d-d73752a1f915/01a27bac-5d03-7344-8dac-17249e984ae7/01a27bac-5e91-70a5-bd42-d000ccc2c313.mp3)。
- 研究问题：一个 Agent 基准的任务、运行环境、Harness 和评分协议怎样配合？Harbor 的可重复执行与 Terminal-Bench 的榜单比较分别保证什么？哪些环境差异会改变模型排名？
- 获取边界：官方 RSS 与单集页中完整 JSON-LD 的原题、日期、音频已核对；整页请求曾超时，不宣称准备时已完整读过正文。

### P02 · The Cognitive Revolution · Rillet：Agentic ERP 与实时账簿

- 单集：[The Zero-Day Close: Rillet's Stephen Hedlund on Agentic ERP, Real-Time Books & Outcome Pricing](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)
- 日期：2026-12-16；语种：英文；准确时长：4671 秒（77 分 51 秒）。
- GUID：`12d39272-f4a0-11f1-adf9-1f2b66ebb4b0`。
- 官方音频：[稳定 RSS 转写入口](https://pdst.fm/e/mgln.ai/e/1113/pscrb.fm/rss/p/traffic.megaphone.fm/RINTP5193847232.mp3)。保留此入口，不保存带时效签名的重定向 URL。
- 研究问题：交易处理、现金对账、权限与审计怎样进入 Agent 工作流？“零日结账”的定义、人工介入和归因条件是什么？按结果定价如何处理责任与失败？公司数字按嘉宾自报核对。

### P03 · 42章经 · 沈爱翔：SaaS 的变化与 AI 机会

- 单集：[那些年的 SaaS 创业者，今天怎么样了？｜对谈订单来了创始人爱翔](https://www.xiaoyuzhoufm.com/episode/6b1aae398b841ef58e5ea55a)
- 日期：2026-12-12；语种：中文；准确时长：2955 秒（49 分 15 秒）。
- GUID：`6b1aae398b841ef58e5ea55a`。
- 官方音频：[转写入口](https://media.xyzcdn.net/648b0b641c48983391a63f98/nh-AxbxYRqzGY64yReAH2-WYVRWu.m4a)。
- 研究问题：SaaS 的交付、收费和客户关系中，哪些成本或价值可能被 AI 改写？从节目实际案例区分已发生的经营变化与未来推演，解释传统工作流向 Agent 迁移的条件。

### P04 · 硅谷101 · E264：AI 安全与人机共存

- 单集：[E264｜密码破译、模型成精、操控人类，聊聊AI安全与人机共存的未来](https://sv101.fireside.fm/278)
- 日期：2026-12-08；语种：中文；准确时长：6019 秒（100 分 19 秒）。
- GUID：`0990e8ed-4754-4506-924b-3008364eeddf`。
- 官方音频：[转写入口](https://aphid.fireside.fm/d/1437767933/f0f20376-8faf-4940-b920-84af6c734e2d/0990e8ed-4754-4506-924b-3008364eeddf.mp3)。
- 研究问题：密码学风险、模型行为风险与人类认知影响对应哪些不同威胁？节目事件有哪些一手证据？怎样区分能力展示、真实攻击条件和长期推测，判断防护机制的范围？

### P05 · 三五环 · 少楠：AI 让我们更轻松了吗

- 单集：[No.236 少楠：AI 让我们更轻松了吗？](https://www.xiaoyuzhoufm.com/episode/6b1fda4a8b841ef58e6489b9)
- 日期：2026-12-14；语种：中文；准确时长：3448 秒（57 分 28 秒）。
- GUID：`6b1fda4a8b841ef58e6489b9`。
- 官方音频：[转写入口](https://media.xyzcdn.net/5e280fab418a84a0461faa3c/nvvYsHX6pWQJL1ukBAfbr3wAgENX.m4a)。
- 研究问题：任务更快完成为什么未必带来更轻松的体验？从具体使用案例拆解产出速度、验收负担、目标膨胀与注意力变化，区分个人经验与可推广的效率判断。

### P06 · 乱翻书 · 即梦 AI：短剧与内容定制

- 单集：[292.对话即梦AI：短剧只是开始，所有的内容品类都值得重做一遍](https://www.xiaoyuzhoufm.com/episode/6b20ad921cf81347ed92befa)
- 日期：2026-12-15；语种：中文；准确时长：2405 秒（40 分 5 秒）。
- GUID：`6b20ad921cf81347ed92befa`。
- 官方音频：[转写入口](https://media.xyzcdn.net/61358d971c5d56efe5bcb5d2/noKh8g1tvAb2rds-3CNm5HtWaeG5.m4a)。
- 研究问题：AI 改变内容生产的哪一段流程，创作者还承担哪些工作？内容定制需要怎样的质量、控制性与成本条件？区分模型能力、产品设计和分发机制，核对官方案例的实际范围。

### P07 · 开始连接 LinkStart · 张宏江、苏煜：持续学习

- 单集：[Vol.140｜张宏江苏煜硅谷对谈：AI 有了更强的模型，还需要持续学习吗？](https://www.xiaoyuzhoufm.com/episode/6b14e6d38b841ef58e569b76)
- 日期：2026-12-06；语种：中文；准确时长：2231 秒（37 分 11 秒）。
- GUID：`6b14e6d38b841ef58e569b76`。
- 官方音频：[转写入口](https://media.xyzcdn.net/63ff0da51b1faf8a0b70b337/ntV8sWbTd37_f41nHw4M3jxL4_bq.m4a)。
- 研究问题：更强底座、上下文与记忆、检索、权重更新分别改变什么？如何定义“持续学习”的收益并测量遗忘、反馈质量与分布变化？保留两位嘉宾的分歧，不把不同机制合成一个结论。

### P08 · 屠龙之术 · AI 模型“进化论”：能力、成本与安全

- 单集：[AI模型“进化论”——孔雀、食物与天敌——40页PPT solo](https://www.xiaoyuzhoufm.com/episode/6b15ac0b1cf81347ed84ce50)
- 日期：2026-12-07；语种：中文；准确时长：2038 秒（33 分 58 秒）。
- GUID：`6b15ac0b1cf81347ed84ce50`。
- 官方音频：[转写入口](https://media.xyzcdn.net/6507bc165c88d2412626b401/nrv9S0ceXIeWIHeXS9HuB-pUR3Fq.m4a)。
- 研究问题：能力展示、资源约束与安全压力怎样影响模型发展路径？逐一检查进化论隐喻背后的技术主张、证据与可反驳条件，核对评测和成本口径。
- 材料边界：PPT 仅从官方说明给出的入口获取；缺失时注明未读视觉材料，不编造幻灯片内容。

### P09 · Interconnects · RSI 的人类因素

- 单集：[RSI's human factors](https://www.interconnects.ai/p/rsis-human-factors)
- 日期：2026-12-08；语种：英文；准确时长：447 秒（7 分 27 秒）。
- GUID：`substack:post:228296838`。
- 官方音频：[RSS 转写入口](https://pscrb.fm/rss/p/prfx.byspotify.com/e/claritaspod.com/measure/api.substack.com/feed/podcast/228296838/c7e01e6328c9c02dedf0ad27b86e0cb7.mp3)。HEAD 返回通用二进制类型，执行时仍须核验真实音频格式与完整性。
- 研究问题：递归自我改进链条中，人类目标、研究组织、评估与资源分配影响哪些环节？哪些环节能自动化，哪些需要外部可核验反馈？将作者预测与已有事实分开。
- 体裁边界：这是短篇音频文章，不是长访谈。全期转写后结合原文及其实际引用的一手材料深入分析，不虚增节目内容。

### P10 · 卫诗婕｜漫谈 Light the Star · 李楠：AI、硬件与商业

- 单集：[97.2026 年终复盘系列【1】：消失的中间层：AI 正在改写的硬件与商业世界｜对话怒喵李楠](https://www.xiaoyuzhoufm.com/episode/6b1941218b841ef58e5cc5b8)
- 日期：2026-12-10；语种：中文；准确时长：5755 秒（95 分 55 秒）。
- GUID：`6b1941218b841ef58e5cc5b8`。
- 官方音频：[转写入口](https://media.xyzcdn.net/6627fda4b56459544087d86a/nigjTaL3cFMXFh9_zqRlNpWG_Utu.m4a)。
- 研究问题：AI 对硬件成本、产品接口与产业价值分配的影响建立在哪些条件上？哪些“中间层”正在变化，哪些仍受制造、可靠性和服务约束？用一手产品与技术资料复核关键数字，保留嘉宾判断的范围。

## 技术博客任务 B01–B10

每项完整读取文章；官方研究摘要页较短时，精读其链接论文中支撑核心问题的部分。厂商结果按作者自报处理，未运行的配置与性能不称为复现。

### B01 · MiniMax · Finance Last Exam：金融 Agent 的交付评测

- 原文：[MiniMax Research: Finance Last Exam — Can Frontier AI Survive an MD’s Final Sign-Off?](https://www.minimax.io/blog/finance-last-exam)
- 官网发布日期：2026-12-05。
- 研究问题：原子二元检查、权重和最终签字红线分别测什么？为什么部分得分与实际可交付性可能分离？核对 28 个工作流、模型轨迹、裁判与红线评分的口径，讨论私有评测包给独立验证带来的边界。

### B02 · vLLM · Qwen4-35B-A3B：百万上下文的服务成本

- 原文：[Qwen4-35B-A3B on vLLM: Day-0 Support](https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b)
- 官网发布日期：2026-12-04。
- 研究问题：稀疏注意力、固定状态、N-gram 主机嵌入、KV 格式与 MTP 怎样改变显存和解码成本？做可复算的内存拆解，核对单请求速度、硬件与采样条件；区分能容纳的上下文长度与实际长上下文任务质量。

### B03 · Hugging Face / ServiceNow AI · EVA-Multilingual：语音 Agent 跨语言评测

- 原文：[EVA-Bench Goes Multilingual: What English Scores Don't Tell You](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)
- 官网发布日期：2026-12-02。
- 研究问题：英语评测遗漏哪些实体识别、语法和语言切换错误？比较本地化任务、语言感知裁判、EVA-A 与 EVA-X；检查 213 个场景、9 种语言和系统比较的分母与一致条件，分析关键标识符准确性。

### B04 · Amazon Science · Agent 后训练：提高样本效率

- 原文：[Toward sample-efficient agentic post-training](https://www.amazon.science/blog/toward-sample-efficient-agentic-post-training)
- 官网发布日期：2026-11-30。
- 研究问题：稀疏终局奖励怎样产生信用分配问题？文章的轨迹复用、修订反馈与蒸馏方法分别从哪里增加学习信号？沿文中关联论文核对代表方法的对照与消融，区分样本效率、计算效率和跨任务泛化。

### B05 · OpenAI · Shirudo：AI 生成防护与运行时验证

- 原文：[OpenAI and Cisco introduce Shirudo](https://openai.com/index/introducing-shirudo)
- 官网发布日期：2026-11-23。
- 研究问题：Codex 生成的临时 shield 如何进入 eBPF 运行时，谁验证并批准部署？签名、eBPF verifier 与 TPM 各自证明什么？沿官方技术演示和代码检查受控攻击及正常请求的证据，区分临时防护与完整补丁；本任务只做研究，不在用户机器部署防护。

### B06 · Apple Machine Learning · CoRe：理解与生成的共同表征

- 原文：[CoRe: Jointly Learning Contextual Representations for Understanding and Generation](https://machinelearning.apple.com/research/core-contextual-representations)
- 官网标注：2026 年 12 月；页面只明确月份，日级日期不编造。
- 页面关联论文：[CoRe publication](https://arxiv.org/abs/2611.31397)。准备时只确认链接，尚未精读论文。
- 研究问题：理解与生成如何共同塑造图像及文本表征？固定训练数据和架构时，联合训练、冻结表征和不受理解约束的生成分别怎样比较？解释连续流、probe 与少步蒸馏，核对生成及理解指标的对照范围。

### B07 · PyTorch · TorchTLX：编译器中的 GPU 特化

- 原文：[TorchTLX](https://pytorch.org/blog/torchtlx)
- 官网发布日期：2026-12-01。
- 研究问题：TorchInductor 的通用优化与架构特定 TLX 内核如何衔接？模板竞争、融合与自动调优何时有效？核对所报加速的 GPU、形状、基线和端到端范围，并解释 Agent 内核探索与可复用编译器机制的关系。

### B08 · AMD ROCm · Octave KV：三位 KV 缓存

- 原文：[Octave KV: A Native 3-bit KV Cache for AMD GPUs in vLLM](https://rocm.blogs.amd.com/software-tools-optimization/octave-kv/README.html)
- 官网发布日期：2026-12-04。
- 研究问题：旋转、码本、尺度和 RoPE 维度处理怎样影响容量与误差？拆解三位标称格式的实际存储开销，比较缓存容量、prefill、decode、MTP 和任务质量；分别保留 RDNA/CDNA、上下文长度与精度基线条件。

### B09 · Anthropic · FlashProve：可验证的模型推理

- 原文：[Progress on provable inference for large language models](https://www.anthropic.com/research/provable-inference)
- 官网发布日期：2026-11-02；页面更新时间另记，不替代首发日期。
- 研究问题：模型承诺与 zkSNARK 推理证明绑定了哪些计算、输入和输出？量化、整数算术、权重隐藏与架构公开各有哪些假设？结合技术报告、代码和 Lean 声明核对证明开销与比较条件，明确“来自指定计算”与“答案正确”的不同保证。

### B10 · NVIDIA Developer · Tensor Flop Utilization：从遥测衡量计算效率

- 原文：[Measure GPU Compute Efficiency at Scale with NVIDIA Tensor Flop Utilization](https://developer.nvidia.com/blog/measure-gpu-compute-efficiency-at-scale-with-nvidia-tensor-flop-utilization)
- 官网发布日期：2026-12-04。
- 研究问题：TFU 怎样用 Tensor Core 活动和时钟估计效率，与 MFU/HFU 的分子分母有何差别？从正文及关联论文核对混合精度、重计算、通信与内存瓶颈下的偏差，解释训练和推理不能简单共用同一个高分标准。页面的 AI 自动摘要不替代正文和论文。

## 准备阶段已排除的来源

下面四项仅记录选材变化，不加入 20 项任务，也不标为“已学习”。

| 原候选 | 实际获取结果 | 最终任务 |
| --- | --- | --- |
| [AI炼金术：胡宁 / ZooWork](https://www.ximalaya.com/sound/1041524564) | 单集页返回验证码；RSS 音频与其中明确给出的官方目标均 HEAD 403 | P03：42章经 / 沈爱翔 |
| [Ai2 DR Tulu 2](https://allenai.org/blog/dr-tulu2) | eacli 读取 403；同一官方页面只读 HTTP 降级仍 403 | B04：Amazon / Agent 后训练 |
| [Google Agent Anomaly Detection](https://developers.googleblog.com/en/catch-token-misuse-with-agent-anomaly-detection/) | eacli 读取超时；只读 HTTP 降级也超时 | B05：OpenAI / Shirudo |
| [Mistral Keyrings / TextOrca](https://mistral.ai/news/keyrings-textorca-watermark) | eacli 读取超时；只读 HTTP 降级也超时 | B09：Anthropic / FlashProve |

## 推进顺序与索引回填

播客音频合计 33364 秒，约 9.3 小时。下面按研究主题分四组，执行顺序可随转写就绪情况调整；分组仅供导航，每完成一项就交给同一个 Reviewer 修改优化，验收后立即提交推送，再写下一项。

| 组 | 任务 | 研究主线 |
| --- | --- | --- |
| 1 | P01、P02、B01、B04、B05 | 评测、企业工作流、训练反馈与运行时防护 |
| 2 | P03、P05、P07、B02、B09 | 价值与验收、持续学习、服务与推理保证 |
| 3 | P06、P10、B06、B07、B08 | 内容与硬件、共同表征、编译与缓存 |
| 4 | P04、P08、P09、B03、B10 | 安全与发展假设、多语评测、测量口径 |

每篇回填对应来源的状态和报告链接：

- `podcast-learning/PODCAST_UPDATES.md`：精选播客已存在的单集条目；同一来源在速览与节目分组出现时同步更新。
- `podcast-learning/TECH_PODCAST_UPDATES.md`：技术播客已有对应条目；不为填表强行把产业访谈升级为技术主干。
- `web-surfing/TECH_BLOG_UPDATES.md`：文章对应条目。
- 必要的领域和总报告索引按实际工作流更新。某来源没有条目时补入正确清单，不重复新增或随意改渠道注册表。

本轮任务文件和进度文件只保留公开来源、报告路径、实际状态与交付结果，原操作及私有原文定位信息留在仓外恢复记录中。

## 完成标准

只有全部满足才将 goal 标记为 `complete`：

1. P01–P10、B01–B10 均各有一篇独立且完成本次研究问题的报告，总计 20 篇，无重复材料；替换有明确记录。
2. 10 期播客均完成全期转写、忠实润色与实际内容审查；10 篇文章完整读取，核心技术主张完成必要的一手资料复核，未实测边界如实说明。
3. 20 篇最终版本均完成专用 subagent 的独立 Review 与必要修订优化，核心问题已解决、Review 结论为“通过”，审查版本与提交版本一致，主 Agent 已验收；无需改动的报告有明确核验依据，不能用自审或仅派出审查任务抵扣。无需额外评分门、第二个 Reviewer 或全仓回归。
4. 报告的元数据、引用、关键数字、内容和本地链接已核对；本轮进度中的 Review、修订和交付状态与实际产物一致，对应固定清单与必要报告索引已更新，旧任务和历史链接保留。
5. 每项均在本篇 Review 和验收后单独通过仓库脚本提交并立即推送；最后的进度同步也已推送，最终交付提交在 `origin/main` 实际引用中得到确认。仅本地写完、仅提交、Review 缺失或推送结果未知不算交付完成。
6. 最终汇报“播客 10/10、技术博客 10/10、Review 20/20、总计 20/20”，给出 20 篇报告入口、每项简短 Review/修订摘要、交付提交和远端确认，并简述实际替换与未实测边界。若尚有缺口，报告真实数量与恢复位置，不提前宣称完成。
