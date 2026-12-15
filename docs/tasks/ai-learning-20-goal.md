# 20 个 AI 深度学习任务：goal 执行说明

此文件是可交给 `/goal` 的任务说明。目标是完成 **10 档不同播客各 1 期、10 个技术博客渠道各 1 篇，共 20 个独立学习任务和 20 篇可独立阅读的报告**。选题检查日期为 2026-12-15；准备本文件时未找到这 20 个来源对应的已完成专题报告，10 篇技术文章的原文入口均取得 HTTP 200。播客原始音频合计约 13.4 小时。

## 工作范围与规则

在 EverAgent 仓库内执行。先读取根 AGENTS.md、[报告工作流](../REPORT_WORKFLOW.md)、[提交与公开安全](../PROTOCOL_COMMON.md)，再按当前任务读取 podcast-learning 或 ai-learning 的 AGENTS.md 和相关技能。报告采用根级 everagent-report；播客采用 transcription、report-writing，按体裁需要使用 episode_analysis。报告与索引遵循实际仓库规则，不预加载无关资料。

- 开始时核对工作区、现有报告和三个固定清单。保留用户已有改动，不自动派工、切换模型或重建其他会话。根据 source_url/source_urls 精确查重；日报、参考文献提及和主题相近不算完成了本来源。
- 每项任务产出一篇独立中文深度学习报告。播客报告放入 podcast-learning/reports/，技术文章报告放入 ai-learning/reports/knowledge_reports/，文件名遵循领域约定。总览或合并综述不能抵扣独立任务。
- 开篇先写“概述”，再写“取景框 f(x)”：解释作者让读者如何看问题，以及这一视角怎样改变判断。正文围绕问题组织，说明机制、证据、适用边界与仍待回答的问题，不机械凑章节或字数。
- 正文区分作者主张、可核验事实、报告推断和未实测项。关键数字保留单位、分母、版本、硬件、数据与比较条件；用一手论文、代码或文档复核重要技术主张。必要时做可复算的轻量实验，不强制训练或部署大模型，不把未执行的实验写成复现。
- 播客必须取得全期转写和精编润色稿，不能只读标题或 shownotes 就标为 completed。采用用户指定的静默转写 worker；依据现有清单和官方 RSS 精确匹配 enclosure。下面的音频链接是准备时取得的官方备用入口，执行时核对是否仍对应同一期。人名、术语、数字用官方说明或一手资料校准，无法确定的内容标 [?]。
- 通过 eacli 查询后台任务时保留原操作，恢复或读取原结果，不因等待而重复提交。转写控制重载并发；等待期间推进技术文章。所有获取与转写静默执行，不打开浏览器 UI 或播放器。
- 完整转写、完整润色稿、原始网页和临时调用结果保存于私有位置或仓外临时目录。公开仓仅保留报告、来源、必要摘录和脱敏审计收据；报告不包含执行设备、账号、远端路径或 job/request 标识。
- 来源发布时间用官方绝对日期核对，并与研究/更新日期分别记录。保留报告规定的元数据，使用 source_url/source_urls 标明真实材料与版本。

## 10 个播客任务

以下时间和时长来自选题时取得的官方资料。原节目入口用于报告匹配；音频链接用于转写，不用音频 URL 取代单集身份。

### P01 · 十字路口 Crossing · 戴嘉润：AI 攻防、安全评测与创业

- 原节目：[戴嘉润：AI 攻防、安全评测与创业](https://www.xiaoyuzhoufm.com/episode/6b1e858a8b841ef58e62a960)
- 官方音频：[转写备用入口](https://media.xyzcdn.net/60502e253c92d4f62c2a9577/nvRE9nH0B9IaTwAucdRnZS0cwGro.m4a)
- 北京时间发布日期：2026-12-14；原时长：3815 秒。
- 研究问题：AI 攻击能力、Agent 安全基准与防守机制怎样联系？节目所述重大事件有哪些可核验的一手来源，安全创业的机会建立在哪些假设上？

### P02 · Latent Space: The AI Engineer Podcast · Lovable：编程 Agent 的工程与结果质量

- 原节目：[Lovable：编程 Agent 的工程与结果质量](https://latent.space/p/lovable)
- 官方音频：[转写备用入口](https://podcasts.beehiiv.com/3967c1f2-cb97-4eb0-a5c0-21a1d2579408/01a15fdf-0e93-7e1a-880d-d73752a1f915/01a26192-840d-7894-b643-ea17fb4598a3/01a26192-8792-7df2-9dc6-36b0157ff112.mp3)
- 北京时间发布日期：2026-12-11；原时长：2184 秒。
- 研究问题：多个编程 Agent 都能生成可编译代码后，怎样评价真实结果质量？Lovable 的模型、产品与工程流程怎样配合？

### P03 · No Priors · Scott Wu：Devin、模型选择与企业 AI 工程

- 原节目：[Scott Wu：Devin、模型选择与企业 AI 工程](https://podcasts.apple.com/us/podcast/how-devin-hit-%241-3b-in-2-years-cognition-ceo-scott/id1668002688?i=1000806758495)
- 官方音频：[转写备用入口](https://traffic.megaphone.fm/PDP6562642866.mp3)
- 北京时间发布日期：2026-12-10；原时长：2911 秒。
- 研究问题：Devin 的模型选择、默认行为、企业部署与安全边界如何配合？将嘉宾披露的业务数字与可独立核验的事实分开。
- RSS GUID：`9f4e991a-f453-11f1-870a-5fa37c4fd105`。Apple 链接已按此 GUID 匹配；执行时用官方 RSS 再核对音频和日期，不能用节目首页替代单集。

### P04 · Practical AI · 更安全的 AI Agent：零信任与风险管理

- 原节目：[更安全的 AI Agent：零信任与风险管理](https://share.transistor.fm/s/0c5ed172)
- 官方音频：[转写备用入口](https://pscrb.fm/rss/p/dts.podtrac.com/redirect.mp3/media.transistor.fm/0c5ed172/d96f8855.mp3)
- 北京时间发布日期：2026-12-10；原时长：2779 秒。
- 研究问题：零信任原则如何落实到 Agent 的权限、工具、数据和执行链？风险管理与防守机制的适用边界是什么？

### P05 · The TWIML AI Podcast · Mohsen Ghafoorian：视频生成中的注意力成本

- 原节目：[Mohsen Ghafoorian：视频生成中的注意力成本](https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation)
- 官方音频：[转写备用入口](https://pscrb.fm/rss/p/traffic.megaphone.fm/MLN7229781978.mp3)
- 北京时间发布日期：2026-12-09；原时长：3813 秒。
- 研究问题：视频生成中的注意力成本具体指什么？如何区分模型效率、用户注意力与端到端生成质量，并核对节目使用的定义和证据？

### P06 · NVIDIA AI Podcast · Gabriele Corso：Boltz、开源模型与药物发现

- 原节目：[Gabriele Corso：Boltz、开源模型与药物发现](https://podcasts.apple.com/us/podcast/why-most-drug-candidates-fail-and-how-ai-can-help/id1186480811?i=1000806547870)
- 官方音频：[转写备用入口](https://cohst.app/pdcst/9V4R8T/traffic.megaphone.fm/NVC5644730409.mp3)
- 北京时间发布日期：2026-12-09；原时长：1486 秒。
- 研究问题：Boltz 的开源模型、药企数据微调、Agent 和算力瓶颈怎样组成研发流程？区分结构预测、候选筛选与临床有效性。
- RSS GUID：`284941ba-f3ba-11f1-a7c3-8f725812138a`。Apple 链接已按此 GUID 匹配；执行时用官方 RSS 再核对音频和日期，不能用节目首页替代单集。

### P07 · The Cognitive Revolution · Diogo Almeida：Jev、校准决策与单位成本智能

- 原节目：[Diogo Almeida：Jev、校准决策与单位成本智能](https://www.cognitiverevolution.ai/jev-the-system-1-model-typesafe-ai-s-diogo-almeida-on-maximizing-intelligence-from-latent-space)
- 官方音频：[转写备用入口](https://pdst.fm/e/mgln.ai/e/1113/pscrb.fm/rss/p/traffic.megaphone.fm/RINTP6259809047.mp3)
- 北京时间发布日期：2026-12-06；原时长：9413 秒。
- 研究问题：Jev 的 RLCD、结构化程序状态、带类型输出与校准决策是什么？单位成本智能、可靠性和 KV 缓存相关主张有哪些证据与限制？
- 该期为 Latent Space 内容的转载。先确认版本关系，只计本任务一次，不再为同一访谈另开重复任务。

### P08 · 张小珺Jùn｜商业访谈录 · 齐俊元：Personal Agent、操作系统与新网络

- 原节目：[齐俊元：Personal Agent、操作系统与新网络](https://www.xiaoyuzhoufm.com/episode/6b1ac8891cf81347ed8c0e05)
- 官方音频：[转写备用入口](https://media.xyzcdn.net/626b46ea9cbbf0451cf5a962/nk4QA7GOnJ2ZEksJrC4Yd0F5Jy_L.m4a)
- 北京时间发布日期：2026-12-11；原时长：16307 秒。
- 研究问题：从完整访谈理解个人经历、再次创业、Personal Agent 与操作系统结合、新网络推演的关系；聚焦 AI 主线，同时保留前半部分对其判断的影响。

### P09 · Machine Learning Street Talk · Jeremy Avigad：AI 能证明，是否也理解

- 原节目：[Jeremy Avigad：AI 能证明，是否也理解](https://podcasters.spotify.com/pod/show/machinelearningstreettalk/episodes/AI-Can-Prove-It--Does-It-Understand-It---Jeremy-Avigad-e3tnc5i)
- 官方音频：[转写备用入口](https://traffic.megaphone.fm/APO4687334330.mp3)
- 北京时间发布日期：2026-12-07；原时长：2851 秒。
- 研究问题：形式化证明可验证，是否意味着模型或人理解了证明？区分证明正确性、解释、研究价值和哲学立场。

### P10 · 开始连接 LinkStart · Vivix 刘宇：视频模型与实时交互

- 原节目：[Vivix 刘宇：视频模型与实时交互](https://www.xiaoyuzhoufm.com/episode/6b1a80621cf81347ed8b9821)
- 官方音频：[转写备用入口](https://media.xyzcdn.net/63ff0da51b1faf8a0b70b337/nu4gK-FAGUdfo0dawDqej1Pk3OPR.m4a)
- 北京时间发布日期：2026-12-11；原时长：2694 秒。
- 研究问题：实时交互视频与离线生成有什么机制差异？低比特量化、流式推理、画质、延迟与内容消费之间怎样取舍？

## 10 个技术博客任务

完整读取原文；有关联论文、技术报告或代码时，精读支撑本任务核心问题的部分。以下渠道各占一个任务，不以同一篇文章的多个语言版本凑数。

### B01 · OpenAI · 模型对齐的评测、监测与对抗审计

- 原文：[How we measure alignment ｜ OpenAI](https://openai.com/index/how-we-measure-alignment)
- 研究问题：静态评测、训练及部署监测、对抗审计分别发现什么、遗漏什么？如何判断证据足以支持对齐结论？

### B02 · Anthropic · 用预训练损失衡量前沿能力的边界

- 原文：[Measuring model capabilities for pacing the frontier \ Anthropic](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
- 研究问题：预训练损失能否作为前沿能力进展的尺度？核对与后训练、可监测性、安全判断相关的论证，并与已有 Perplexity 报告作必要对照。

### B03 · vLLM · Semantic Router v0.5：路由决策与 Agent 接入

- 原文：[vLLM Semantic Router v0.5 Ariadne: Routing the World's Intelligence ｜ vLLM Blog](https://vllm.ai/blog/2026-12-02-v0.5-vllm-sr-ariadne-release)
- 研究问题：Semantic Router 的决策模型、请求分流和 Agent 接入如何工作？它与后端模型及 Harness 的责任边界在哪里？

### B04 · Hugging Face / IBM Research · CUGA：工具配置与 Harness Engineering

- 原文：[Harness Engineering Through Configuration: What VAKRA Taught CUGA](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra)
- 研究问题：固定底座模型后，工具配置、多步执行和回答格式怎样影响 CUGA 的结果？核对 VAKRA 对照和消融，判断哪些经验可迁移。

### B05 · Amazon Science · Chronos-3：用自然语言引导时间序列预测

- 原文：[Introducing Chronos-3: Steering forecasts with natural language - Amazon Science](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)
- 研究问题：自然语言如何进入时间序列预测？检查条件信息、数据划分、预测误差和信息泄漏风险，区分研究评测与真实部署。

### B06 · Google DeepMind · 科研数据整理与逐条引用验证

- 原文：[Google Antigravity: Agentic Scientific Literature Workflows — Google DeepMind](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity)
- 研究问题：科研数据整理与引用核验分别怎样执行？一条引用支持论点需要什么证据，怎样处理遗漏、歧义与错误归因？

### B07 · Apple Machine Learning · FastFrames：交互视频的延迟拆解

- 原文：[FastFrames: Video Generation at Interactive Latency - Apple Machine Learning Research](https://machinelearning.apple.com/research/fastframes-video-generation)
- 研究问题：FastFrames 的端到端延迟花在哪里？核对 VAE 解码、KV 缓存与生成主体的取舍，区分逐帧延迟、总延迟和画质指标。

### B08 · PyTorch · TorchCodec 1.0：AI 媒体处理层

- 原文：[TorchCodec 1.0: The Media Layer of PyTorch - PyTorch](https://pytorch.org/blog/torchcodec-1-0-the-media-layer-of-pytorch)
- 研究问题：TorchCodec 的媒体解码、张量输出和底层 API 如何进入 AI 数据处理链？明确性能条件、功能范围和迁移边界。

### B09 · AMD ROCm · ATOMesh：编码 Agent 的预填充与解码分离

- 原文：[Compute Less, Hold More: Prefill/Decode Disaggregation for Coding Agents with ATOMesh on AMD Instinct MI355X GPUs — ROCm Blogs](https://rocm.blogs.amd.com/software-tools-optimization/atomesh-pd-serving/README.html)
- 研究问题：长程编码 Agent 的计算、缓存、工具等待怎样影响服务？分析预填充与解码分离的机制、负载模型和对照条件。

### B10 · NVIDIA Developer · NIM 调优：缓存、批量与推测解码

- 原文：[How NVIDIA NIM Tuning Delivers 2x Throughput for Open Models ｜ NVIDIA Technical Blog](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models)
- 研究问题：NIM 的缓存、批量、推测解码怎样组合？复核吞吐、延迟、硬件和请求负载条件，避免把单项倍数外推到所有场景。

## 四批推进与保存进度

执行时创建一份简洁的任务进度表 docs/tasks/ai-learning-20-progress.md，逐项记录任务 ID、当前阶段、实际报告路径、来源与验收缺口、交付提交。阶段可用“待读取 / 转写中 / 写作中 / 已验收 / 已推送”；以实际产物和结果更新，不把预计完成写成完成。

| 批次 | 任务 | 重点 |
| --- | --- | --- |
| 1 | P01、P02、B01、B02、B03 | 安全、编程 Agent、能力测量与路由 |
| 2 | P03、P04、B04、B05、B06 | 企业 Agent、工具配置、预测与科研验证 |
| 3 | P05、P06、P10、B07、B08 | 视频、AI 制药、实时交互与媒体处理 |
| 4 | P07、P08、P09、B09、B10 | 决策模型、个人 Agent、证明与推理服务 |

这是默认顺序，可根据转写就绪情况调整；同一任务只计一次。按用户启动目标时的最新要求，每完成并验收一项任务就保存报告、进度和必要索引，使用 scripts/ecommit.sh 提交，再使用 scripts/egit.sh push 普通推送到已核对的 origin/main，核实实际推送结果，不等待本批其它任务完成。仅提交相关内容，保留已有无关改动；不强推、不自动 stash/reset。身份或公开内容检查失败时按仓库规则处理，不能绕过检查。

每完成一篇，回填对应入口：

- podcast-learning/PODCAST_UPDATES.md：对应节目单集的报告链接。
- podcast-learning/TECH_PODCAST_UPDATES.md：已有对应条目的学习状态与报告链接。
- web-surfing/TECH_BLOG_UPDATES.md：对应文章的学习状态与报告链接。
- 领域及总报告索引：按实际仓库工作流更新。没有对应原条目时，在正确位置补入来源，不重复添加同一材料，不随意改渠道注册表。

## 失败、替换与持续推进

单一来源失败时先检查结构化错误，使用同一官方来源的 RSS、单集页、公开原文或可用的一手备用入口；已知配额错误、验证码或限速不反复撞请求。保留已完成工作，继续其它可执行任务。

若某个材料确认不可获取或缺乏足够原始内容，可从固定清单中选择同主题、尚未完成学习的材料替换：优先保留原节目或原渠道；仍须保持 10 档不同播客和 10 个不同技术博客渠道。沿用原任务 ID，在进度表写明原链接、真实失败原因、新链接和替换理由；不能静默换题。转写 worker 不可用时继续文章任务，不能用 shownotes 代替完整播客学习。

不要因一轮结束或完成部分报告就停止推进原目标；也不能把仍有硬阻塞的任务计为完成。遇到不可继续的条件或运行预算到达系统限制时，保留准确进度、原操作和下一步恢复入口，依实际 goal 工具契约处理状态。

## 完成标准：必须达到 20/20

只有下列条件全部满足，才能将目标标为完成：

1. P01–P10 和 B01–B10 各对应一篇独立报告，共 20 篇，实际材料不重复；有替换时记录完整。
2. 10 期播客均完成全期转写、润色与实际审查，保存可追溯来源和必要审计信息；10 篇技术文章均完整读取原文。论文、代码与未实测范围如实说明。
3. 每篇完成必要的来源、引用、关键数字和报告内容检查；status 与实际完成情况一致。无需自动追加独立 Reviewer、分数门或全仓回归。
4. 20 个报告文件及其本地链接可读，固定清单和必要报告索引已回填，历史条目与有效报告链接未丢失。
5. 20 项任务均在各自完成后通过仓库提交入口并完成推送，最后一次交付在 origin/main 的实际引用中得到确认。仅本地生成、仅提交或推送状态未知不算交付完成。
6. 最终汇报给出“播客 10/10、技术博客 10/10、总计 20/20”，附 20 篇报告入口、交付提交与推送结果，说明实际替换和未实测边界。
