---
title: "EVA-Multilingual：语言迁移怎样改变语音 Agent 的交付与评测"
domain: "ai-learning"
report_type: "knowledge_report"
status: "completed"
updated_on: "2026-12-16"
source_url: "https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual"
source_urls: ["https://arxiv.org/html/2605.13841v3", "https://github.com/ServiceNow/eva", "https://github.com/ServiceNow/eva/blob/main/docs/metrics/README.md", "https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py", "https://github.com/ServiceNow/eva/blob/main/src/eva/utils/pass_at_k.py", "https://github.com/ServiceNow/eva/blob/main/scripts/add_culture_data.py"]
source_published_on: "2026-12-02"
semantic_tags: ["voice-agent", "multilingual-evaluation", "benchmark-validity", "entity-resolution", "llm-as-judge"]
---

# EVA-Multilingual：语言迁移怎样改变语音 Agent 的交付与评测

## 概述

ServiceNow-AI 将 EVA-Bench 的 213 个企业场景扩展到九种语言，考察六套语音 Agent 系统。文章的主要发现是：英语成绩难以代表其他语言，任务完成和交谈体验也可能朝不同方向变化。语言迁移不只影响语音识别；它还影响名字怎样写入工具参数、歧义是否需要澄清，以及礼貌、性别和借词怎样被评分器判断。[原文](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

这项工作给学习者提供了一个更具体的问题：从用户说出的音，到数据库中正确的状态变化，中间哪些表示转换可能失败？只有在任务、业务规则、系统配置与评分口径相互对应时，跨语言分数才具有解释价值。文章给出的是受控模拟评测，尚不足以推断真实地区部署的总体表现。

**提炼句：** 语言能力要沿着“听见、澄清、调用、交付”的整条链路衡量。

## 取景框 f(x)

**x｜问题：** 为什么英语中表现良好的语音 Agent，换一种语言就可能交付错误，应该怎样判断这个差距？

**f｜取景框：** 将语言迁移看成任务链路中表示与语用规则的变化，而不只是把一句话翻译成另一种语言。

**f(x)｜判断变化：** 先检查最终业务状态及关键实体是否正确，再分析语音、推理和交互哪里失配；比较模型时同时检查评分器是否接受当地合法表达。这个框架适用于共享业务规则的多语服务，地区特有政策、文化和真实来电条件还需另测。

## 同一个任务，为什么会产生新的失败方式

用户说出一个诊断码后，系统要把声音解释为符号，再把符号转成工具需要的字段。日语中的 Q 与数字 9 可以共享读音；如果来电者已经说明是字母，Agent 仍写入数字，那么流畅的复述也无法弥补错误的记录更新。文章还展示了印地语拼读 Datadog 时多添一个字母导致查找失败的案例。这里的难点是保存标识符身份，而不是让整句话读起来更自然。[语言失败案例](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

一个自拟例子可以说明两种识别标准的差别：一段 100 个词的通话只错了一个字符，普通词错率可能很低；但若这个字符位于支付确认码中，下游查询仍会失败。因此总体转写质量与关键实体的可用性应分开衡量。EVA 原版设置了关键实体转写诊断，结合音频、转写和工具日志分析，而不将一般 WER 当成业务成功代理。[原版论文 §3.2.3](https://arxiv.org/html/2605.13841v3)

另一类错误与任务状态不同：法语中的说话人性别、称呼方式，或日语敬语可能不合适，即使工具执行正确也会降低自然度与信任。印地语中常见的英语混用则可能完全合法。若裁判把全部借词都视为错误语种，分数就会惩罚正常表达。

**本报告的推断：** 迁移失败至少有三个位置：声音到实体、实体到工具字段、表达方式到当地交互规则。不能看到低分就统一归因为底座推理不足；需要查看失败的实际工具参数和交互轨迹。

## 本地化数据怎样保持比较对象一致

EVA 场景包含用户目标、persona、决策路径、工具数据库和预期结果。用户模拟器通过实时音频与被测系统互动，工具执行器读写每个场景的数据，结束后再评分。模拟器自身也可能偏离目标，原版框架会检查其行为与语音保真度，失败时重新生成对话。[原版论文 §3.1](https://arxiv.org/html/2605.13841v3)，[框架架构](https://github.com/ServiceNow/eva#%EF%B8%8F-architecture)

多语扩展保留原任务和业务规则，对来电者名字、电话号码、开场请求等做本地化，并让这些变化一致进入模拟器输入、数据库与预期结果。这是跨语言比较的重要控制：如果用户说的是新名字，预期结果却仍绑定旧名字，测出的失败首先属于数据不一致。

这次发布已与受过训练的母语语言专家合作编写裁判指导：语音保真度接受当地合法的字母、数字和时间读法；faithfulness 检查借词、配置性别与关键歧义；简洁性允许当地正常的礼貌表达；对话推进检查是否遗漏必要澄清。这些规则使合法表达与业务错误得以分开。[语言感知指标](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

为继续新增语言，官方生成脚本还处理场景别名、开场语、WER 规范化及初始裁判指导。这里的自动生成工具与本次发布的专家工作应区分：脚本明确提醒新生成的语言指导需要母语者复核，并支持用审核过的翻译固定值替代 LLM 输出。生成成功不能代替数据库完整性与样例对话检查。[语言扩展说明](https://github.com/ServiceNow/eva#adding-a-language)，[生成脚本](https://github.com/ServiceNow/eva/blob/main/scripts/add_culture_data.py)

这种设计提高了可比性，也限制了外推：它研究同一套英语来源业务在不同语言中的执行，不等于研究九个地区原生的服务政策、流程与客户期待。真实部署还要加入当地工作流、口音、背景噪音与混合语种条件。

## 完成任务与交谈体验为什么要分开

EVA-A 检查任务完成、faithfulness 和语音保真度；EVA-X 检查推进对话、简洁性与轮次时序。原版的任务完成以最终数据库状态与预期状态的哈希比较为依据；最终状态相同不自动证明每个中间动作都合规。faithfulness 补充检查过程中的依据和政策，语音保真度检查实际说出的关键实体。这样能区分“最终状态正确但误报费用”与“说得自然但状态改错”。两组指标分别判定，体验通过不要求准确性先通过。[论文 §3.2、附录 E.3.1](https://arxiv.org/html/2605.13841v3)，[聚合代码](https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py)

文章将每组 pass 概括为三个分量都达到阈值。读取的当前官方代码则明确区分适用性：标为 `skipped` 的分量不参与判定，其余适用分量必须全部通过。比较时优先读取 `normalized_score`，没有规范化分数才读取原始 `score`；因此量表不同的原始分数不能直接代入下表。[聚合定义](https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py)

| 复合 pass 指标 | 分量 | 通过阈值 |
| --- | --- | --- |
| EVA-A | task completion | = 1.0 |
| EVA-A | faithfulness | ≥ 0.5 |
| EVA-A | agent speech fidelity | ≥ 0.95 |
| EVA-X | conversation progression | ≥ 0.5 |
| EVA-X | turn taking | ≥ 0.8 |
| EVA-X | conciseness | ≥ 0.5 |

某个必需的指标对象缺失或报错，或者全部分量都被跳过时，pass composite 为 `None`。如果仅跳过一个分量、其余两个通过，代码仍可给出 pass=1。这并不代表三项能力都已得到验证，因此成功率应同时说明有效记录数、跳过项与覆盖范围。代码另有 `mean` composite，用可取得分量求平均；它与上述通过率含义不同。诊断指标帮助解释失败，但不直接组成 EVA-A/EVA-X。[指标文档](https://github.com/ServiceNow/eva/blob/main/docs/metrics/README.md)，[聚合代码](https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py)

语言感知裁判需要改变“什么是合法表达”，同时保持业务目标。允许正常敬语使句子更长，并不意味着允许无关重复；接受当地数字读法，也不意味着允许工具字段改变。裁判的校准因此是测量方法的一部分。

## 跨语言指标不能套用独立试验的概率公式

本文评测英语、欧洲法语、欧洲西班牙语、意大利语、德语、荷兰语、日语、韩语和印地语，覆盖航空客户服务、医疗人力资源与 IT 服务管理三个领域。英语每场景三次试验，其他语言一次。单语言 pass@1 描述这些运行的平均成功：先在各领域内汇总场景，再把三个领域的均值各按 1/3 加权，避免场景较多的领域主导分数。与英语的差值也按同一场景配对，先算领域内平均差，再对三个领域等权。[统计方法](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

95% 置信区间来自领域内重采样场景的 10,000 次 bootstrap；差值使用配对 bootstrap，显著性使用配对置换检验。Holm–Bonferroni 校正覆盖 384 项检验家族，即六套系统 × 八种非英语语言 × 八个指标。文章所报 153 个显著负差对应这些检验，不是失败场景数；没有显著差异也不能证明系统语言组合等价。[统计方法与结果](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

多语统计仅使用九种语言都得到评分的场景：

| 指标 | 本文的含义 | 阅读时的边界 |
| --- | --- | --- |
| multilingual pass@1 | 每个场景在九种语言中的 pass@1 平均，再汇总 | 平均表现可能掩盖某种语言的集中失败 |
| multilingual pass^k | 同一场景在全部九种语言中都通过 | 衡量跨语言交集，需要配对记录 |
| 原版论文重复试验 pass^k | 逐场景用成功率估计的 k 次方，再对场景平均 | 估计同语言独立未来试验的可靠性 |
| 当前代码 observed pass^k | 从同一场景已有试验中不放回抽取 k 次，全通过的比例 | 有限观察样本的组合统计，不等于上述理论估计 |

原版论文正文与附录 A 定义的是逐场景成功率的 k 次方，当前聚合代码把这一项标为 `theoretical`，同时输出 `observed`。若某场景有 n 次有效试验，其中 c 次成功，后者为组合数之比 C(c,k)/C(n,k)，前者为 (c/n)^k；k 是要考察的试验次数，C(a,b) 表示从 a 项中选 b 项的方式数。例如自拟的五次试验中四次通过，k=5 时 pass@1=0.8、pass@5=1、observed pass^5=0，theoretical pass^5=0.8^5≈0.328。这些量分别回答平均、至少一次成功、已有五次全通过和估计未来五次独立全通过的问题。[原版定义 §3.2.4、附录 A](https://arxiv.org/html/2605.13841v3)，[组合统计实现](https://github.com/ServiceNow/eva/blob/main/src/eva/utils/pass_at_k.py)，[聚合实现](https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py)

原版英语评测的十二套系统、每场景五次试验，不能移植成本文多语扩展的配置。多语文章没有充分说明英语三次试验如何与其他语言的一次试验合成“所有语言通过”，本报告不补造这一步，也未重算交集。通用 `aggregation.py` 可以解释分量阈值、重复试验与缺失值处理，但并未实现本文的三领域等权和九语言交集，不能单靠这个模块复现多语统计。[原版设置 §4.1](https://arxiv.org/html/2605.13841v3)，[多语方法与试验限制](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

通用代码内部还有一项覆盖差别：普通场景均值排除 `None` 记录，用剩余试验求平均；重复试验的复合 pass@k/pass^k 则排除试验不足或任一试验 composite 为 `None` 的整个场景。两类统计可能使用不同的有效场景集合，比较时需要查看各自计数。[缺失值与重复试验聚合](https://github.com/ServiceNow/eva/blob/main/src/eva/metrics/aggregation.py)

自拟算术例子：四个场景、两种语言，第一种通过场景 1、2，第二种通过 3、4，则两种语言成功率都为 0.5，平均也是 0.5，交集却为零。若第二种也只通过 1、2，平均仍为 0.5，交集变成 0.5。可见只看边际成功率无法求出交集，不能机械地把九种语言成功率相乘；同一个任务的难度会使它们相关。

## 从结果能得出哪些判断

日语条件下，Cartesia Managed Agents 与 ElevenAgents 的 EVA-A pass@1 分别由英语的 0.86、0.79 降至 0.32、0.26，低于 Gemini 3.8 Live Extended Thinking (Low) 的 0.50。这个对照支持“需要按目标语言选系统”，却没有隔离 STT、LLM、TTS 与托管框架各自的贡献。本文比较四套 S2S 系统与两套级联系统，架构、模型和运行配置同时不同。[结果与系统名单](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

文章将平均 EVA-A/EVA-X 差值概括为约 −17/−11 点，较精确值为 −16.5/−10.6 点。差值按 0–100 尺度报告，相应成功率按 0–1 尺度报告；这里是百分点变化，不是相对下降百分比。作者认为复合指标的下降可能大于单个分量，因为任一适用分量从通过转为失败都足以改变 composite pass，但这种幅度关系并非数学上必然成立。[平均差值](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

跨语言共同通过的范围进一步缩小：文章报告 Cartesia 的准确性从英语 0.86 到全部九语言通过仅 0.07，没有系统在全语言准确性上超过 0.12；体验方面 ElevenAgents 为 0.71，下一名为 0.23。这说明良好的共同交互体验仍可能与共同业务正确性分离。这些数值按文章的多语聚合口径读取，不能直接反推为通过场景数/213，也不是实际部署成功率。[全语言结果](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

**本报告的判断：** 可靠迁移需要同时看目标语言成绩、业务失败类型、跨语言共同通过的范围和评分有效覆盖。先用配对轨迹定位标识符、澄清、工具调用或交互问题，再做固定其他条件的组件替换实验，才能把系统差距缩小为成因判断。这种后续实验是研究设想，本报告未执行。

## 材料与局限

已完整读取技术文章，核对官方 README、指标文档、设置文档相关部分、语言扩展脚本、聚合代码与 pass@k 辅助函数，以及原版论文 v3 的方法和评测可靠性章节。原版人工验证对四项裁判指标各使用 63 段未用于开发的对话、每段由两位专家标注；文本标注者可见模型身份匿名的裁判输出与分析，语音保真度标注者听音频并对照预期文本。本报告据此把它视作有人工核对的证据，不把文本标签解释为完全看不到裁判输出的盲标结果。原版验证不能自动证明新增语言指导具有同等可靠性，文档与代码的当前状态也不等于发布日期的不可变快照。[论文附录 E.2](https://arxiv.org/html/2605.13841v3)

本次未运行 EVA、调用语音模型或重算完整多语结果。项目网站只取得 React 页面外壳，未读取其交互结果表；上述数字以文章明确展示的结果为范围。九种语言不含普通话与阿拉伯语，模拟声音不代表真实来电人群；非英语一次试验也不足以评估同语言的重复运行可靠性。现有证据能支持受控任务链路中的迁移问题，不能据此选择适用于所有企业和地区的最佳语音 Agent。
