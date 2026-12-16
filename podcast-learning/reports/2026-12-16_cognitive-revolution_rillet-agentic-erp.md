---
title: "Rillet 与 Agentic ERP：连续结账、权限控制和结果归因"
domain: "podcast-learning"
report_type: "episode_summary"
status: "completed"
updated_on: "2026-12-16"
source: "The Cognitive Revolution"
source_url: "https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing"
source_urls: ["https://www.rillet.com/blog/reach-zero-day-close", "https://www.rillet.com/product/continuous-close-ledger", "https://www.rillet.com/product/bank-reconciliation", "https://www.rillet.com/product/audit-compliance", "https://modelcontextprotocol.io/specification/2025-11-25/server/resources"]
show: "The Cognitive Revolution"
guest: "Stephen Hedlund"
episode_date: "2026-12-16"
episode_timezone: "Asia/Shanghai"
source_published_at: "2026-12-15T16:00:10.000Z"
transcript_visibility: "private"
transcript_path: null
polished_transcript_path: null
transcript_source_ref: "sha256:b15f2cf27109de3aa194dbe3b09e2b461de2686c520f88f69dfc13c8fbe39c32"
transcript_native_source_ref: "sha256:e6a6308989d5ff0b97f7523ddbb0e56cb9d9e0f1b574343cc4ab3fe4565b576b"
polished_transcript_source_ref: "sha256:28bca3eb1ace36ee7e3196254951d75610a9ee64262641390c6af96eac8a587e"
transcript_audit_path: "reports/transcripts/2026-12-16_cognitive-revolution_rillet-agentic-erp.audit.json"
transcript_segments: 16
transcript_time_scope: "input_chunks_not_sentence_timing"
duration_seconds: 4596.167
source_metadata_duration_seconds: 4671
semantic_tags: ["agentic-erp", "continuous-close", "human-approval", "auditability", "outcome-pricing"]
---

# Rillet 与 Agentic ERP：连续结账、权限控制和结果归因

## 概述

Stephen Hedlund 从自己在 Walmart 使用 SAP 的经历讲起，说明 ERP 为什么成为复杂企业的财务记录底座，又为什么难以替换。Rillet 的方向是让实时集成、确定性记账规则和 Agent 协作分担原来集中在月末的工作。嘉宾用“零日结账”描述部分客户在新月份第一天完成结账的体验；官网则将它解释为把核对、记账与审查分散到整个期间，让期末成为最后确认。[官方单集](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)，[公司对零日结账的解释](https://www.rillet.com/blog/reach-zero-day-close)

本期最有用的区分是：规则明确的计算由软件稳定执行，Agent 利用跨系统上下文提出判断，人对重要动作承担审批与解释职责。自动化速度、账簿质量和商业价值是不同结果，需要分别测量。迁移加速、三人财务团队及新定价方式来自嘉宾和公司叙事，不能直接成为行业通则。

**提炼句：** 连续结账的收益来自提前完成可核对的工作，同时保留对判断与例外的控制。

## 取景框 f(x)

**x｜问题：** Agent 怎样进入企业账簿，既减少等待，又使每次状态变化有依据、有责任人？

**f｜取景框：** 把财务自动化看成“记录—判断—授权—入账—核对”的链路，而不是单个模型回答问题。

**f(x)｜判断变化：** 评价系统时，应查看哪一段变快、哪些动作仍须批准、错误怎样追溯，以及净收益如何归因。这适用于可连接业务系统、结果可复核的工作流；罕见交易、政策选择和战略表达仍需要领域判断。

## ERP 的困难来自相互依赖的业务状态

合同签署之后，企业还要生成发票、跟进收款、确认收入、安排费用分摊并产出报表。发票金额、现金到账和某期确认的收入不是同一个量。嘉宾以软件、硬件和多年合同的差异说明，ERP 必须保存这些关系，而不仅是把 PDF 字段抄进表格。[单集，输入块约 5–10 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

可以把本期工作流概括为下图。它是本报告的示意，不代表 Rillet 的完整架构：

```mermaid
flowchart LR
  A[合同与业务记录] --> B[规则计算与计划]
  B --> C[账簿及待核对记录]
  D[银行流水与其他上下文] --> E[Agent匹配或提出建议]
  C --> E
  E --> F[权限与人工审批]
  F --> G[确认记录和差异处理]
  G --> H[报表与期间锁定]
```

系统替换因此有两类成本：数据转换是否正确，以及旧流程、授权、历史状态和人员协作能否继续运行。嘉宾过去的 SAP Treasury 墨西哥项目与另一家公司 NetSuite 迁移是不同案例；后者原计划 9–12 个月，实际 18 个月，不能将它们拼成一个统一成本基线。

嘉宾把新平台的迁移速度拆成了不同步骤：Stripe 连接约 60 秒，旧系统数据的抽取、清洗和导入可由 Agent 在若干分钟内完成，同时需要审查、批准和审计轨迹。他说早期客户较常并行运行两个系统，现在这种做法减少。这里描述的是他的客户经验，不证明所有迁移都无需并行验证。**本报告的判断：** 连接建立、数据转换和全程迁移验收应分别计时；历史余额、业务规则与权限能否对应，不能由一个连接步骤的速度代替。[单集，输入块约 35–45 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

## 判断任务为什么超出固定集成

主持人追问：既然 Salesforce 的成交记录可以直接进入 ERP，为什么仍需要 AI？嘉宾的回答是，固定集成能处理明确字段，但例外上下文可能存在于邮件、销售沟通和其他系统中。例如催款程序按日期自动发信，可能忽略客户刚向销售解释的付款延迟。[单集，输入块约 10–15 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

现金对账是具体的中间任务：系统依据金额、日期、付款备注和发票或供应商账单候选建立匹配；Agent 可以提出最可能的关联，人再处理不确定情况。嘉宾用付给 Salesforce 的 1,000 美元款项举例，说明要辨认这笔出款对应哪张账单。官网进一步说明，无法匹配的银行流水可展示候选，支持一笔对应多条记录，也有差额调整与排除等操作。这些能力说明匹配不是单一金额相等判断，也不等于已经完成收入确认。[单集，输入块约 15–20 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)，[银行对账产品说明](https://www.rillet.com/product/bank-reconciliation)

**本报告的推断：** 一个实用的交付物应包括匹配依据、候选冲突、来源记录与最终确认。Agent 自报“99% 有把握”不能自动当成经校准的统计置信区间；要知道这类案件在实际验证中错了多少，才能用概率阈值管理自动化。

另一个例子是按四个部门人数分摊一张 100 万美元账单。嘉宾给出 100、50、10、50 人，总计 210 人，Agent 从工资系统取数、生成分摊表，再交人审查批准。**本报告的分析：** 若已授权按人数分摊，计算就是“账单金额 × 部门人数/总人数”；需要上下文判断的是取数时点、部门归属和分摊依据是否适用。模型负责取得与解释材料，公式执行和审批可以由明确规则约束。[单集，输入块约 35–40 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

## “零日结账”把工作移到哪里

官网描述的 Continuous Close 包括数据及时同步、自动生成支持性 schedule、处理核对、审查差异、签署清单任务与锁定期间。省去月末集中重建不等于省去全部审查；官网也明确 AI 提议、人工批准。[连续结账账簿](https://www.rillet.com/product/continuous-close-ledger)，[零日结账指南](https://www.rillet.com/blog/reach-zero-day-close)

这使结账速度和账簿质量需要分开测量：期末还剩多少未处理事项、首次报表何时可用、之后修改了多少、关键记录能否追溯。如果只是更早导出一份需要不断改动的报表，不能据此证明更快获得了可信经营信息。

嘉宾把实时账簿连接到预算与现金管理：当业务快速变化，晚十天知道费用与利润，可能错过调整机会。这里还需要一个条件：业务事件和外部数据足够及时，否则账簿实时更新也可能只是实时呈现不完整信息。这个条件是本报告的分析，节目没有给出系统性对照实验。

## 权限、审批和审计分别解决什么

嘉宾强调 Agent 可拥有与人不同的权限、批准条件和金额阈值，例如只访问收入或应付相关信息。官网进一步展示按金额分层审批、职责分离、期间与子账簿锁定，以及对提议、批准、拒绝和访问的记录。[审计与控制产品说明](https://www.rillet.com/product/audit-compliance)

主持人以“把欺诈降到零可能妨碍正常交易”的观点追问错误与追责，嘉宾用金额阈值回答：人可能只看高于某个金额的记录，而 Agent 可扩大审查覆盖。本报告只将这段阈值讨论用于理解审批工作流，不把它当作审计重要性标准或允许差错的规则。扩大审查覆盖能否降低错误，还要看实际检出、漏报和误报；节目没有给出对照数据。[单集，输入块约 25–35 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

这些机制有不同作用：访问权限限制能读取什么；操作权限限制能改变什么；审批决定谁允许这次变化；审计记录让事后能够反查依据与责任。把一次操作记录下来，并不能使错误操作变正确。金额较低也不等于无风险，多个小额错误可能累积，例外类型与权限范围仍需检查。

官网对 Aura 的表述是 Agent 先准备、由人授权，未获批准不入账；访谈则讨论可以配置不同批准阈值。报告不把它们合成为“所有 Agent 都可以在小额时自动入账”的产品承诺。确定性集成、预设规则与 AI 提议也需要区分，才能解释自动化率与审批并存的情况。

收入确认是另一个边界。嘉宾将确定性执行与政策建议分开：Agent 可以观察回款情况并提出政策调整，但不应自行改变已授权规则。他假设“30% 客户未付款”，并由此举出少确认收入的建议；这是嘉宾用于解释建议来源的例子，不是本报告认可的会计公式。确定性执行也只是重复执行给定规则，规则是否适用仍须判断。本报告未作具体会计政策判断，也未取得公司 SOC 审计报告；官网披露的审计机构和报告存在性仍属于公司资料，不证明任何客户的实际账簿都正确。[单集，输入块约 35–40 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

## 跨 Agent 连接的关键是完整且受控的操作

访谈以 Salesforce 的成交及尚未签约的邮件为例：明确成交事件可以用软件集成；未完成交易的意向可能帮助更新佣金和现金预测。后一类记录必须保留不确定程度，不能把“准备签”变成已签合同或已收现金。[单集，输入块约 45–50 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

嘉宾又提到某个 MCP 使用链路不能传递 PDF 附件，以及项目管理工具不能通过接口创建所需字段。前者不能概括为协议普遍不能承载二进制：MCP 的 2025-11-25 resources 规范已有 `mimeType` 与 base64 `blob`。协议能表达数据，并不保证特定客户端、服务端、邮件工具和权限共同支持“读取并发送附件”这一整条动作。[MCP resources 规范](https://modelcontextprotocol.io/specification/2025-11-25/server/resources)

**本报告的推断：** 选连接器时，应沿实际工作检查读取、修改、附件、批量处理和失败返回，而不仅是确认存在一个 MCP 或 API。节目对平台限制外部 Agent 的批评属于嘉宾与主持人的市场判断；本报告没有把具体站点的现行访问政策逐一验证，也不据此判断其安全或商业动机。

两人对交互界面也有区别。主持人表达了减少传统 UI 操作的愿望；嘉宾则说自己不喜欢始终只聊天，因为财务人员还要下钻数字、查看假设与来源。他提到一位客户主要通过 Agent 界面结账，同时仍能回到产品中检查操作。这是单个客户的使用体验，不代表所有客户无需其他界面。它支持的设计判断是：减少手工录入，可以与保留可检查的记录同时实现。[单集，输入块约 50–55 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

## 经营数字和定价为什么需要归因

| 节目中的数字或例子 | 其实际支持范围 | 不能据此得出的结论 |
| --- | --- | --- |
| 主持人引用 99.7% 交易自动入账、87% 客户剩余待审记录低于 1% | 前者是产品自动化指标；后者来自主持人引用的客户分析，均非本次取得的客户原始数据 | 99.7% 正确率、87% 客户无需审批或审计 |
| Mercor 三人财务团队与十亿美元级业务规模 | 节目与公司描述的客户案例 | 所有财务职能仅三人完成、Rillet 单独造成全部人效收益 |
| Stripe 集成约 60 秒、数据转换若干分钟 | 嘉宾描述的具体连接或转换步骤 | 所有复杂 ERP 在数分钟内完成迁移和验收 |
| 以 10 万美元人工成本对比 2 万美元 token 支出 | 嘉宾举出的定价思路 | 已测得普适的 80% 成本节约 |

主持人说 Mercor 达到约 20 亿美元，嘉宾说已超过 30 亿；官方单集的 AI 生成说明另引 ARR、gross annualized revenue 与 run rate。这些口径不能混为过去十二个月已确认收入，本报告不据此计算人均会计产出。上述关键数字缺少同口径原始客户数据，按节目陈述读取。

Mercor 案例还有一个比团队人数更具体的机制：嘉宾说它要先支付研究参与者，再等待实验室相关资金到账，因此现金波动较大，快速知道可用现金尤其有价值。他也以年付软件费用在期间内分摊说明，团队处理的不只是银行匹配。这些是嘉宾对该客户工作方式的描述，不能把现金流需求、外部工具和团队经验共同产生的收益全部归给 Rillet。[单集，输入块约 55–60 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

目前嘉宾说明 Rillet 收取基础费用，并测试按回款结果或其他价值收费；这是探索中的方案，而非已公布的统一收费规则。他也认为团队中不同 Agent 做不同任务，席位数难以代表价值。他同时指出，token 用得多会带来更高账单，若客户看不见对应价值，这种收费也难成立；因此按 token、按结果和基础费是不同的计价依据。[单集，输入块约 55–65 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

按结果收费的难点在于谁造成结果。一个 Agent 催收了 100 万美元，其中多少本来就会到账？是否扣除争议款、退款、坏账、人工核验和 token 成本？**本报告提出的评估方法**是先定义结果、结算时间、反事实基线和失败责任，再计算可归因净收益。节目没有展开合同条款和责任分配，不能把“有结果”直接等同于“有可收费的增量价值”。

## 服务行业与财务岗位的变化仍是预测

访谈后段讨论财务工程、前线实施服务，以及自主部署可能降低迁移壁垒。主持人认为，更能自主部署的系统可能使实施团队缩小；嘉宾则强调，很多客户仍不会把 Agent 配到可用状态，服务公司会转向嵌入客户现场、搭建并维护 Agent。他猜测这类模式未来可能占服务公司约一半收入，但没有给出预测依据。这两种判断之间的张力是：部署能力增强，与客户实际采用能力不足，可以同时存在。[单集，输入块约 60–65 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

财务人员也不一定偏爱新工作：嘉宾谈到自己喜欢搭 Excel 模型，工程师朋友对转为管理 Agent 有复杂感受。他认为现有模型还远未穷尽用途，但这种采用判断不证明实施服务一定消失，也不证明所有人都更喜欢监督 Agent。[单集，输入块约 65–70 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

这个分歧值得保留：节约了手工操作时间，可能增加系统监督与异常判断，也可能扩大团队想完成的工作范围。岗位内容与招聘人数不会由一项自动化功能直接决定。实时信息用于董事会与经营决策是嘉宾的正面愿景；他对实时公开市场披露反而有所顾虑，报告不将其合成为单一全面实时化主张。

嘉宾用营销预算解释“更战略的财务”具体做什么：能看到不同投入的回报，就可能把简单拒绝支出改为建议另一种支出方式。这个愿景依赖数据与归因，而不仅是报表更早出现。更快得到数字，是否真能改善经营决策，还需要观察实际决策与后续结果。[单集，输入块约 70–75 分钟](https://www.cognitiverevolution.ai/the-zero-day-close-rillet-s-stephen-hedlund-on-agentic-erp-real-time-books-outcome-pricing)

## 材料与未验证范围

本报告基于当前官方音频的全期转录，完整对照原稿、规范稿和忠实润色稿的正文与修改，并核对官方单集、公司产品与指南、MCP 规范相关条文。广告、片尾歌与结尾说明保留在私有材料中；未核定的供应商和网络名称没有用于技术结论。官方 shownotes 和网站字幕也是自动生成材料，不构成独立人工核验。

正文时间仅用于导航，指当前音频的输入块范围，不是精准发言时间。当前媒体与 RSS 标称时长相差约 74.833 秒，原因未明，网站字幕轨道也有偏移；原生对齐状态 `needs_review` 保留，不能把结构覆盖检查解释为逐词准确。具体时长、对齐警告与私有材料哈希分别保存在[转录收据](transcripts/2026-12-16_cognitive-revolution_rillet-agentic-erp.audit.json)中。

未部署或使用 Rillet、未访问真实客户账簿、未重算经营指标与迁移成本，也未检查非公开审计报告。本文完成的是全期访谈学习和公开机制核对，公司的效果与合规主张仍需实际目标环境的证据。
