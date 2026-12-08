---
title: "/goal 深度解析：Claude Code 与 Codex 的持续执行、完成判定与恢复机制"
domain: "ai-learning"
report_type: "knowledge_report"
status: "completed"
created_on: "2026-12-07"
updated_on: "2026-12-07"
semantic_tags: ["goal_mode", "agent_harness", "claude_code", "codex", "agent_evaluation", "long_running_tasks"]
---

# /goal 深度解析：Claude Code 与 Codex 的持续执行、完成判定与恢复机制

## 概述

给编码 Agent 一个复杂任务，执行到某个阶段后，它可能返回一段进度说明。任务仍有工作要做，用户却需要再次发送“继续”。`/goal` 把目标保留在会话中，并由客户端安排后续执行，让跨越多个回合的工作能够持续向一个完成条件推进。

Claude Code 和 Codex 都提供这个入口，但公开材料说明了不同的控制方式。Claude Code 在执行回合结束后，把目标与对话交给另一个小模型判断。Codex CLI 0.172.0 的公开实现保存目标状态，在会话空闲且目标仍为 `active` 时提交下一轮，执行模型通过 `update_goal` 声明完成或受阻。两者都把连续执行接到了会话生命周期上，验收证据进入系统的方式和停止路径各有差异。[Claude Code 文档](https://code.claude.com/docs/en/goal#how-evaluation-works) · [Codex 目标运行时](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L434)

本文完整读取了 Claude Code 的 `/goal` 文档，精读了 Codex 命令参考的对应章节，并补查 Claude hooks 文档与 Codex 固定版本代码。研究时点为 2026 年 12 月 7 日。本机只做版本和功能开关检查，结果为 Claude Code 2.1.336、Codex CLI 0.172.0，后者的 `goals` 开关为 `stable / true`。本文没有运行两套客户端的长程目标对照实验，不能据此比较完成率、平均成本或无人值守成功率。

**提炼句**　判断一个持续执行功能是否可靠，需要同时看它怎样取得下一次执行机会，以及它依据什么证据接受完成声明。

## 取景框 f(x)

**x｜问题**　用户把一个跨回合任务交给 Agent 后，谁决定它继续、停止或等待，如何确认最后停下时实际交付了要求的结果？

**f｜取景框**　把目标执行看成“任务状态、证据、执行条件”之间的反馈关系。目标定义要达到的状态，证据说明当前离它有多远，客户端决定下一轮能否启动。执行模型的判断、验收模型的判断、运行时的状态转换都需要放回这个关系中理解。

**f(x)｜判断变化**　“持续运行多久”只能说明执行持续性。验收时还需要追到当前文件、测试或外部对象，确认它们与目标范围一致。恢复时也需要读取进程和资源的当前状态，决定继续原工作、重试失败操作，还是等待外部变化。长时间运行所增加的价值，取决于这些反馈有没有改变下一步行动。

## 1. 从一次响应到跨回合任务

### 1.1 一次回合结束发生了什么

本文把一次用户输入或系统续跑触发的执行过程称为一个回合。回合中，模型可能多次读取文件、修改代码、调用工具，再输出最终响应。因此，“一次回合”可以包含大量实际工作。一个持续数小时的任务则可能经历多个回合，每个回合都需要新的启动条件。

这使两个判断有了不同的对象。执行模型在当前回合中要选择下一步操作，客户端在回合结束后要判断是否启动后续工作。Claude 文档明确把 `/goal` 的作用放在后一个位置，上一轮结束时评估条件，未满足就再启动一轮。Codex 对应的连接点是会话空闲事件与目标运行时的续跑方法。[Claude 执行与评估](https://code.claude.com/docs/en/goal#how-evaluation-works) · [Codex 会话空闲事件](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/extension.rs#L179)

普通提示也能要求“完成全部工作再停”，其落实依赖当前回合中的行为。持久目标增加了会话状态和后续调度。某次回合返回进度后，目标仍可保持活动，客户端据此安排下一次执行。这个变化适合解释 `/goal` 的工程价值，也解释了为什么仅把提示写得更强，无法完整描述该功能。

### 1.2 目标、计划与运行环境

目标规定交付结果，计划描述目前怎样接近结果，运行环境决定哪些操作能执行。例如“迁移认证模块并通过验收”是目标，“先查接口、再改调用点、最后跑测试”是计划，仓库、依赖、网络、权限和额度构成执行条件。调查发现新调用点时，计划需要调整，目标中的验收范围仍需保留。

Codex 的续跑模板要求执行模型按当前权威状态推进原目标，并逐项核对引用的文件、规范与交付要求。它也要求有多步工作时维护计划，同时强调计划更新本身不能代替实际进展。这些要求以提示形式提供给模型，具体遵循程度仍需要看执行轨迹与产物。[Codex 续跑模板](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/templates/goals/continuation.md)

用户使用 `/plan` 调查并确定方案，再用 `/goal` 保持目标，是 Codex 官方指南给出的组合用法。0.172.0 的目标扩展还对 Plan 模式作了专门处理，在该模式的回合开始时清除当前回合的活动目标记账。这个代码条件涉及执行模式，不能从“有目标”直接推出所有模式下都采用相同续跑与计费路径。[Codex Prompting](https://learn.chatgpt.com/docs/prompting#goal-mode) · [Plan 模式处理](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/extension.rs#L237)

## 2. 两份文档承诺了哪些操作

### 2.1 命令层面的对应关系

以下比较严格按已读取的文档描述操作。Claude Code 文档的用户命令段主要列出设置、查看与清除，Codex 的对应章节还列出编辑、暂停和恢复。Claude 因错误进入等待或暂停状态的机制，在后文单独解释。[Claude 使用方法](https://code.claude.com/docs/en/goal#use-goal) · [Codex 使用方法](https://learn.chatgpt.com/docs/developer-commands?surface=cli#set-or-view-a-task-goal-with-goal)

| 用户操作 | Claude Code 文档 | Codex 文档 |
| --- | --- | --- |
| 设置目标 | `/goal <condition>` | `/goal <objective>` |
| 查看目标 | `/goal` | `/goal` |
| 编辑目标 | 再设置一个条件会替换活动目标 | `/goal edit` |
| 用户暂停 | 本页未列出对应的暂停子命令 | `/goal pause` |
| 用户恢复 | 解释会话恢复、错误后继续与自动重试 | `/goal resume` |
| 清除目标 | `/goal clear` | `/goal clear` |
| 目标文本长度 | 最多 4,000 个字符 | 非空，最多 4,000 个字符 |

Claude 文档还把 `stop`、`off`、`reset`、`none`、`cancel` 列为 `clear` 的别名，并说明 `/clear` 新建对话时会移除活动目标。Codex 已查命令参考没有给这些别名。使用其中一个客户端的命令经验时，需要先核对另一个客户端的实际语法。[Claude 清除目标](https://code.claude.com/docs/en/goal#clear-a-goal)

复杂目标超出文本长度限制时，Codex 文档建议把细节放进文件，让目标引用该文件。这种写法也能让读者检查一份完整验收要求。例如目标引用 `docs/auth-migration.md` 后，文件中的调用范围、验证方式和交付要求就成为任务理解的重要输入。[Codex 目标长度与文件引用](https://learn.chatgpt.com/docs/developer-commands?surface=cli#set-or-view-a-task-goal-with-goal)

### 2.2 用户命令与模型工具有不同入口

Codex 的用户命令可以编辑或恢复目标，执行模型看到的工具则是 `get_goal`、`create_goal` 与 `update_goal`。0.172.0 的 `update_goal` 工具只接受 `complete`、`blocked`、`paused` 三种状态。恢复活动状态、额度限制和预算限制由用户或系统路径处理。理解这一点，才能解释为什么模型工具参数与界面的全部按钮并不一一对应。[工具定义](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/spec.rs) · [工具参数校验](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/tool.rs#L265)

创建工具的契约要求用户明确请求目标，也要求显式请求后才填写 token 预算。模型通过该工具创建新目标时，遇到尚未完成的目标会得到错误。用户侧的设置与编辑走 `GoalService`，另有目标更新和状态变更的处理流程。把这两个入口合起来看，才能准确理解“可以替换目标”与“创建工具拒绝覆盖未完成目标”为什么能同时成立。[创建工具契约](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/spec.rs#L25) · [目标服务](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/api.rs#L147)

### 2.3 非交互执行怎样观察进展

Claude 文档明确支持在 `-p` 非交互模式中设置目标，一次进程调用可以运行多个目标回合，最终结束时打印结果。以下命令用本文自拟任务展示其官方语法，没有实际执行该目标。[Claude 非交互用法](https://code.claude.com/docs/en/goal#run-non-interactively)

```bash
claude -p "/goal 完成 docs/auth-migration.md 中的迁移与验收" --output-format stream-json --verbose
```

流式 JSON 输出让调用方看到执行中的消息。默认文本输出要等循环结束才打印最终响应，长任务期间的安静不能单独证明进程卡住。仍需结合运行对象和日志判断它是否有进展。文档规定非交互目标可以通过 Ctrl+C 中断进程。[Claude 输出与中断](https://code.claude.com/docs/en/goal#run-non-interactively)

Codex 的主文档把 `/goal` 放在聊天斜杠命令中。本机 `codex exec --help` 列出非交互提示与命令入口，但已查 `/goal` 小节没有给出与上述 Claude 命令对应的 shell 调用示例。本文的 Codex 用法因此以会话内命令与目标工具为依据，具体非交互集成还需核对所用入口如何接受并管理持久目标。

## 3. Claude Code 怎样判断继续和停止

### 3.1 执行回合外的评估器

Claude Code 将 `/goal` 实现为会话范围的 prompt-based Stop hook。执行模型结束回合后，客户端把条件和到目前为止的对话发送给配置的小型快速模型。这个模型返回判断与理由。未达成时，下一轮带着该理由继续。达成时，目标清除并记录 achieved。判断永远无法达成时，目标清除并记录 failed。[Claude 评估机制](https://code.claude.com/docs/en/goal#how-evaluation-works)

| 事件或判断 | 下一步 |
| --- | --- |
| 用户设置完成条件 | 启动执行模型推进任务 |
| 回合结束，仍有后台工作 | 等待结果或检查事件，将新信息交给执行模型 |
| 回合结束，没有后台工作 | 小型模型读取目标条件与对话 |
| 评估结果为尚未达成 | 用评估理由引导下一回合 |
| 评估结果为达成 | 清除目标并记录 achieved |
| 评估结果为无法达成 | 清除目标并记录 failed |

这张流程表描述正常执行与后台等待。错误、使用限制和用户清除构成另外的停止路径。“没有后台工作”来自 Claude 文档的评估时机规则，后文的 Codex 流程表采用其代码中的空闲与状态检查条件。[Claude 后台工作与评估](https://code.claude.com/docs/en/goal#background-work-defers-evaluation)

### 3.2 评估器通过对话接触证据

这个评估模型不调用工具，也不自行读取仓库或测试进程。它只能判断执行模型已经在对话中呈现的内容。因此，“测试通过”的证据需要由执行模型运行测试并呈现结果，“文件存在”的证据需要执行模型读取或验证相关文件。评估器的输入能够包含真实工具结果，也可能包含执行模型的解释，两类内容的证明力度取决于记录本身。[Claude 的证据输入](https://code.claude.com/docs/en/goal#write-an-effective-condition)

一个独立评估调用可以重新判断条件，但它所见世界仍来自同一条对话。假设执行模型遗漏了新接口的一个调用点，且对话中只出现局部测试通过的结果，评估模型可能无法发现遗漏。这是本文从输入机制推出的局限。换用能力更强的评估模型，也需要执行过程先把对应证据取出来。

Claude hooks 文档另外介绍 agent-based hook。这类 hook 可以借助工具检查文件或运行测试，与只返回 JSON 判断的 prompt-based hook 有不同的能力范围。`/goal` 文档明确采用后者，因此不能把 agent hook 的工具访问能力自动归给 `/goal` 评估器。[Prompt-based hooks](https://code.claude.com/docs/en/hooks-guide#prompt-based-hooks) · [Agent-based hooks](https://code.claude.com/docs/en/hooks-guide#agent-based-hooks)

### 3.3 “无法达成”也是模型判断

`Impossible` 是评估器基于当前对话作出的结论。它适合表达已知条件互相冲突或任务要求无法满足的情况，但判断强度仍受输入限制。一个依赖暂时不可用的服务，和一个逻辑上互相矛盾的目标，需要不同的解释。读到 failed 记录时，用户仍应查看评估理由，确认它描述的是哪一种情况。[Claude 三类判断](https://code.claude.com/docs/en/goal#how-evaluation-works)

这也影响目标写法。如果目标同时要求“保留全部现有行为”与“删除其中一项现有功能”，执行者需要先解释两项要求的关系。能被验证的目标通常会明确这次改变哪些行为、保留哪些调用契约，以及采用什么证据验收。此处的例子为本文自拟，用于说明目标里的条件会影响评估模型的推理。

## 4. Codex 怎样把活动目标接回下一轮

### 4.1 持久状态与空闲事件

Codex 0.172.0 保存的目标对象包含目标 ID、线程 ID、目标文本、状态、可选 token 预算、已用 token、累计耗时与时间戳。状态存入 SQLite。目标运行时在会话恢复后读取这些数据，活动目标重新接入运行时，已暂停或其他非活动状态保持对应语义。[目标数据结构](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/state/src/model/thread_goal.rs) · [恢复处理](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L410)

当会话进入空闲状态，目标扩展调用 `continue_if_idle`。该方法检查工具是否可用、有无续跑延后标记、线程管理器与活动线程是否可取得、持久目标是否存在，以及目标是否为 `active`。满足这段检查后，它构造包含目标和预算信息的请求，再调用 `start_turn_if_idle`。启动接口仍可能拒绝自动工作，代码会保留拒绝原因。[续跑检查与提交](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L434)

| 事件或判断 | 下一步 |
| --- | --- |
| 用户保存或更新目标 | 更新目标持久状态与运行时 |
| 线程进入空闲 | 读取目标、延后标记与运行条件 |
| 目标 active，运行条件允许提交 | 提交带目标上下文的下一轮 |
| 状态或运行条件阻止提交 | 保持相应状态并等待 |
| 执行模型仍有工作，目标保持 active | 在后续空闲事件再次尝试续跑 |
| 执行模型调用 update_goal | 保存 complete、blocked 或 paused |
| 回合错误或用量触发限制 | 运行时更新对应停止状态 |

因此，目标保持活动和下一轮真正启动之间还有运行时条件。某次界面仍显示目标时，应沿实际状态和启动原因追踪执行。单凭目标文本存在，无法确认后台仍在工作。

### 4.2 通过执行模型完成验收

Codex 的续跑模板要求模型在宣布完成前，从目标及其引用资料推导每项要求，查当前文件、测试、PR、渲染产物或运行状态，并逐项判断证据是否充分。目标达成后，模板要求调用 `update_goal`，状态为 `complete`。工具处理器接收状态、写回目标并发出更新事件。这条已查路径把验收责任直接交给执行模型。[完成审计提示](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/templates/goals/continuation.md) · [状态更新处理](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/tool.rs#L265)

这里能作出的结论有明确版本范围。该版本所查的目标扩展、续跑模板与工具处理路径，没有展示 Claude 文档描述的那个“每回合结束后由独立小模型作目标验收”的步骤。其他产品层可以配置额外复核，本文没有据此推断所有 Codex 场景的全部评估架构。

### 4.3 提示要求与程序校验分别保证什么

工具说明要求“完全完成后再标记 complete”“用户明确暂停时才标记 paused”“同一障碍持续至少三个目标回合后才标记 blocked”。这些是给模型的行为契约。工具处理器同时做参数和状态校验，但它没有在接受 `complete` 时自行重跑用户的全部测试，也没有把自然语言目标自动转成一套外部验收程序。[工具契约](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/spec.rs#L60) · [状态写回](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/tool.rs#L265)

程序能够拒绝不支持的状态、维护目标 ID、保存用量并控制后续调度。模型需要解释任务范围、获取验收证据并判断是否足够。这种职责划分使语义判断保持灵活，也留下了核对完成声明的必要性。对重要交付，真实测试结果和完整产物仍是用户可检查的依据。

### 4.4 编辑目标时的并发问题

长程任务运行中，用户可能改目标。假设运行时刚读取旧目标，用户此时把它暂停，旧续跑请求随后才提交，就会发生状态与动作脱节。0.172.0 使用目标状态许可串行化外部修改与续跑读取、提交窗口。外部修改会先处理在途记账，再更新持久状态。用量与部分状态更新还携带预期目标 ID，降低旧目标的事件误写新目标的风险。[外部修改与许可](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/api.rs#L147) · [续跑许可](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L434)

这段机制解释了持久目标系统需要处理的另一种正确性。即使模型每次都理解对目标，运行时也需要保证一次续跑依据的状态与用户最后接受的状态一致。目标编辑、暂停、清除和恢复都会参与这条时序。

## 5. 完成条件怎样变成可检查的证据

### 5.1 从目标状态到观察记录

把当前项目或外部对象的真实状态记作 `s`，把目标中的条件记作 `P`。`P(s) = true` 表示当前状态满足目标。例如目标要求八个调用点迁移、验证命令成功、指定行为保留，就需要三项条件同时成立。这里的函数表示本文的分析方式，不代表客户端把目标编译成了数学程序。

执行过程中获得的观察记作 `e`。其中可以包含命令输出、文件内容、当前提交信息和外部服务状态。模型实际上根据 `e` 判断 `P(s)`。只观察了一项局部测试，证据范围就可能小于目标范围。这时，模型所见的“通过”和真实项目的“全部要求成立”之间仍有缺口。

Claude 的评估器通过对话取得 `e`，Codex 的执行模型通过工具结果和当前状态取得 `e`。两条路线都依赖观察覆盖。差别在于谁在何时解释这些证据，不能据此直接推出哪一套系统更可靠。完成率需要在相同任务、环境、权限、模型配置与预算条件下测量。

### 5.2 自拟例子，一项绿色结果的证明范围

设某次认证迁移要求八个调用点全部采用新接口，同时保留令牌过期时的返回语义。执行模型修改了六处，运行单元测试得到成功。单元测试覆盖了新接口的基本行为，却没有加载另外两个调用点，也没有检查过期路径。这份结果能支持被测行为在该运行条件下通过，无法覆盖另外三项尚未验证的要求。

继续下一轮的合理动作可以是查引用关系、编译遗漏调用路径，或者运行过期场景的已有测试。若已有测试没有覆盖指定行为，就需要获得能覆盖它的证据。这里的范围由用户目标决定，不能把“深度”解释成必须新增一套无关测试。

再考虑一个时序变化。回合中测试通过，模型随后调整了同一文件，又引用之前的绿色输出作为最终验收。它用了真实结果，但结果对应修改前的状态。当前提交、执行命令和结果需要能够对应起来。长程任务不断改变项目状态，证据是否仍然有效会随之变化。

### 5.3 数量条件与质量条件

“生成十二份文档”可以按文件数验证，“每份文档都解释清楚源材料的机制”还需要读取内容。若把任务完成条件压缩成文件存在与字数达标，Agent 很容易生成满足数量的文本，而机制解释仍缺关键条件。这个差别同样适用于“代码能编译”与“功能符合要求”。

有质量要求的任务可以把可检查的内容写具体。研究报告需要说明来源、关键机制、适用范围和未验证项。代码迁移需要说明哪些调用行为改变、哪些调用契约需要保留。这样的表达把验收落在对象与关系上，使执行模型和评估模型更容易发现缺失内容。

## 6. 持续执行遇到后台工作

### 6.1 Claude 的评估延期与检查时程

Claude 文档规定，回合结束时若子 Agent 或后台 shell 命令还在运行，就跳过该回合的目标评估。后台工作完成后，结果作为新回合交给执行模型。评估发生在后续一个没有后台工作运行的回合结束时。这使父会话可以等待外部执行，不必立即依据不完整结果验收。[后台工作延期规则](https://code.claude.com/docs/en/goal#background-work-defers-evaluation)

文档的默认首次检查间隔为 30 分钟，后续间隔按初始值的两倍、四倍递增，到四倍后封顶。按默认值即首次 30 分钟，之后等待一小时，再之后每两小时检查。检查让 Claude 查看运行任务与输出，判断继续等待、修复还是停止卡住的任务。`CLAUDE_CODE_GOAL_CHECKIN_MINUTES` 可修改初始间隔，设为 `0` 同时关闭这些检查与目标自动重试。[检查间隔与开关](https://code.claude.com/docs/en/goal#background-work-defers-evaluation)

交互会话空闲时可以由客户端主动启动检查。文档把两次用户输入之间的空闲检查限制为最多三次，第三次会告知空闲检查已暂停。非交互 `-p` 场景的检查依赖回合结束事件。版本条件也不同，基础检查从 2.1.234 开始，空闲主动检查从 2.1.236 开始，间隔与上限在后续版本有调整。因此，复现实例时需要保留客户端版本。[检查触发与版本条件](https://code.claude.com/docs/en/goal#background-work-defers-evaluation)

### 6.2 Codex 对“已验证的等待”的要求

Codex 续跑模板要求区分实际进展、已验证的等待和没有进展。已验证的等待要对应当前仍存活的进程、会话、作业或工具句柄，之前的计划、锁文件或一条旧输出都不足以证明任务还在执行。一次观察超时也不能证明执行失败，模板要求继续查询同一对象或其他权威状态。[Codex 等待与无进展检查](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/templates/goals/continuation.md)

以一个两小时的数据处理作业为例，状态应至少能回答它是否存活、当前结果是否变化、是否进入终态。若每轮只说“作业正在运行”，用户无法区分正常等待与已经遗失执行对象。若查询失败就新开一次处理，则可能在原作业仍执行时造成重复工作。本文的推论是，可靠续跑需要把执行对象的身份带过回合边界。

两份主文档对后台调度的详略不同。Claude 给出了检查时程和交互、非交互差异。Codex 的主文档没有对应的时程承诺，已查代码展示空闲检查与续跑延后标记，模板强调核验当前执行对象。不能把 Claude 的 30 分钟时程迁移成 Codex 的默认行为。

## 7. 停止状态、错误与恢复

### 7.1 Codex 的六种持久状态

Codex 0.172.0 的数据库状态包含六项。下面使用数据库中的 snake_case 名称，其他协议或界面可能显示相应的另一种拼写。[目标状态枚举](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/state/src/model/thread_goal.rs)

| 状态 | 含义与相关处理 |
| --- | --- |
| `active` | 目标处于活动状态，满足运行条件后可以继续 |
| `paused` | 用户明确暂停，自动目标推进停止 |
| `blocked` | 当前目标受阻，需要用户输入或外部状态变化等恢复条件 |
| `usage_limited` | 回合遇到使用额度限制，由运行时写入 |
| `budget_limited` | 目标用量达到配置的 token 预算 |
| `complete` | 模型通过工具声明目标已经完成 |

目标运行时把普通回合错误转成 `blocked`，把使用额度错误转成 `usage_limited`。注释说明，这里处理的是不可再重试或已耗尽重试的回合错误，停止目标续跑用于防止同一错误继续消耗。故障恢复需要看当前错误与资源状态，不能把所有 `blocked` 都解释为目标在逻辑上永远无法完成。[回合错误路径](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/extension.rs#L422)

### 7.2 三种“三次”计数

Codex 的模型契约与两个运行时保护都出现“三次”，它们判定的事件不同。这里的区别会影响读者调试一次目标为什么停下。[工具契约](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/spec.rs#L60) · [运行时记账与保护](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/accounting.rs#L155)

| 判断路径 | 达到阈值的事件 | 谁解释或统计 |
| --- | --- | --- |
| 语义受阻审计 | 同一真实障碍连续出现至少三个目标回合，且无有意义的可执行进展 | 执行模型按提示判断 |
| 空响应保护 | 自动目标回合无活动，并出现空最终响应或相应中断，连续三次 | 运行时代码统计 |
| 执行失败保护 | 当前回合记录指定 `exec` 处理失败，且没有成功工具，连续三回合 | 运行时代码统计 |

空响应保护中的“活动”包括非空消息、推理摘要和多类事件。因此，一个模型反复输出文字却没有推进工作，未必触发空响应保护，它仍需要模型执行无进展审计。执行失败保护也有特定工具与结果条件，一般测试退出非零不能直接等同于该保护的一次计数。[空响应定义](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/accounting.rs#L175) · [执行失败定义](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/accounting.rs#L121)

用户恢复先前 `blocked` 的目标后，工具说明要求重新开始语义受阻审计。若同一障碍再持续至少三个目标回合，模型再次标记受阻。这个要求允许恢复后的新条件发挥作用，也要求模型重新验证障碍是否仍存在。[恢复后的审计要求](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/spec.rs#L60)

### 7.3 Claude 的错误分类

Claude 文档把需要用户修复的错误与其他故障分别处理。自行管理凭据时的认证失败、续登录时磁盘已满、余额耗尽、自动压缩无法处理的上下文溢出、不可用模型，可能清除目标。修复原因后需要重新设置目标。若宿主管理认证，客户端会保留目标，因为宿主能够自行恢复访问。[需要修复的错误](https://code.claude.com/docs/en/goal#errors-you-have-to-fix-clear-the-goal)

其他错误保留目标。交互会话在 2.1.269 及以后对暂时性故障自动重试，三次自动重试后转为暂停。限流、使用限制或结束回合的 hook 等情况会进入等待。若会话已配置为额度恢复后自动继续，目标也会随之恢复执行。错误时的 paused 通知与用户命令中的暂停操作需要按各自入口理解。[重试与暂停](https://code.claude.com/docs/en/goal#other-errors-retry-or-pause-the-goal)

Claude hooks guide 还规定，Stop hook 连续八次阻止结束且中间没有工具调用时，客户端会覆盖阻止决定。`/goal` 文档说明这种没有进展的循环结束后，目标仍保留，用户下一次输入会恢复评估。它与三次空闲检查上限、三次临时错误重试上限分别统计不同事件。[Stop hook 上限](https://code.claude.com/docs/en/hooks-guide#stop-hook-hits-the-block-cap) · [目标无进展处理](https://code.claude.com/docs/en/goal#how-evaluation-works)

### 7.4 恢复目标与恢复进程

Claude 的活动目标可以随 `--continue`、`--resume` 或会话选择器恢复，目标回合计数与计时器重置。从 `claude --resume` 选择器恢复需要 2.1.239 或以后版本。文档只明确这两个计数的重置，不能进一步推断所有用量字段都采用同样重置规则。[Claude 恢复规则](https://code.claude.com/docs/en/goal#resume-with-an-active-goal)

Codex 的目标恢复从持久状态重新建立运行时活动标记，目标对象本身存有累计用量与耗时。两者都涉及“会话保存了什么”，但目标记录恢复和外部进程继续存活是两个条件。Claude 调度文档明确说，恢复会话时不会重启会话结束前运行的后台 Bash 命令和监控。对跨重启任务，需要先查询实际执行对象，再决定下一步。[Codex 恢复](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L410) · [Claude 后台任务恢复限制](https://code.claude.com/docs/en/scheduled-tasks#limitations)

## 8. 预算与运行时间怎样影响目标

### 8.1 Claude 的评估也消耗 token

Claude 文档说明，目标评估调用的 token 消耗计入主执行之外的额外费用。评估使用当前会话配置的供应商，默认小型快速模型可以通过 `ANTHROPIC_DEFAULT_HAIKU_MODEL` 调整。该变量还影响 `haiku` 别名、会话标题生成等用途，设置它会影响目标评估以外的调用。[评估模型与成本](https://code.claude.com/docs/en/goal#evaluation-model-and-cost)

用量分析因此需要区分主执行、目标评估和其他后台工作。假设任务在一次大回合中做完，与在很多很短回合中做完，评估调用次数可能不同。额外评估是否值得，需要结合它拦住了哪些过早结束、又引发了多少无效续跑。两份文档没有给出这样的对照结果。

Claude 文档建议在条件里加入回合或时间条款，例如达到条件或执行二十回合后停止，由执行模型报告进度、评估器据对话判断。这样的条款仍经模型解释。关于进程级时限或具体账单上限，需要另看运行环境的控制方式。[时间与回合条款](https://code.claude.com/docs/en/goal#write-an-effective-condition)

### 8.2 Codex 目标预算的统计口径

Codex 0.172.0 的目标 token 增量按未缓存输入与输出计算。根目标还可累计后代线程报告的 token 消耗。代码对并发记账使用许可，在写入成功后更新基线，避免并行工具结束事件重复计入同一增量。[token 计算](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/accounting.rs#L551) · [后代线程记账](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/extension.rs#L454)

在输入统计满足通常的缓存量边界时，单次用量的关系可以写为

```text
ΔT = (I − C) + max(O, 0)
```

其中，`ΔT` 是用于目标记账的 token 增量，`I` 是该次输入 token，`C` 是其中的缓存输入 token，`O` 是输出 token，单位都为 token。代码还使用饱和运算与非负处理保护边界。这个公式描述固定版本的目标用量定义，实际账单还需要模型、供应商和缓存价格等信息。

自拟数字例子中，某次调用有 20,000 输入 token，其中 18,000 缓存命中，输出 2,000 token，按这一路径的目标增量为 4,000 token。它不能直接换算成费用，也不能用来声称只向模型发送了 4,000 token。输入上下文长度、目标预算用量和账单是不同口径。

### 8.3 达到预算时仍要留下可交接结果

数据库在记账时检查新累计 token 是否达到配置预算，满足条件便更新为 `budget_limited`。目标扩展在相应工具结束事件后可以注入预算提示，要求模型停止新的实质工作、尽快收尾，并报告完成部分和剩余项。目标不再以活动状态自动继续。[预算状态写入](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/state/src/runtime/goals.rs#L501) · [预算收尾提示](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/templates/goals/budget_limit.md)

这些检查与反馈围绕用量事件、工具结束和回合结束进行。[推测] 正在执行的操作和收尾可能在预算触发后产生额外消耗，目标预算限制更适合按上述事件边界解释。超出幅度及不同工具的停止行为需要实测。

工具参数要求预算为正，也能受最大目标预算配置约束。Codex 命令参考没有在 `/goal` 小节给出一个通用的 `--budget` 内联语法，本文因此只说明公开实现的预算能力。使用预算入口时，需要核对所用客户端的界面或工具契约。[预算参数校验](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/tool.rs#L445)

## 9. 权限、hooks 与目标文本的作用范围

Claude 文档明确，设置目标沿用当前权限模式。自动权限批准解决每次工具操作的许可，目标机制解决后续回合的启动。用户使用自动模式可以减少工具级交互，但具体操作仍受会话权限和适用规则约束。[目标与权限模式](https://code.claude.com/docs/en/goal#set-a-goal)

Claude `/goal` 使用 hooks 系统，适用工作区信任要求。设置优先级生效后，若 `disableAllHooks` 为真，或者受管理设置启用 `allowManagedHooksOnly`，该功能不可用。因此，“命令没有出现”可能与 hooks 可用性有关。诊断时要读实际设置与工作区状态，而不能仅根据版本号判断。[功能要求](https://code.claude.com/docs/en/goal#requirements)

Codex 在构造续跑请求时把目标文本放入 `goal_objective` 附加上下文，并标记为 `Untrusted`。这表示用户提供的目标作为任务内容进入解释，指令层级仍由系统处理。一个目标引用外部文件后，执行模型需要理解文件中的任务要求，也需要保持来源与指令的关系。[目标上下文构造](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/steering.rs#L57)

清除目标、停止正在进行的一轮、取消后台任务也各自影响不同对象。Claude 的 `/goal clear` 文档承诺移除目标，Codex 的清除路径删除持久目标并清除运行时活动记账。本文没有用这些入口实测所有后台进程的生命周期，因此“清除目标后是否终止某个既有进程”需要查该进程的状态和客户端的停止操作。[Claude 清除](https://code.claude.com/docs/en/goal#clear-a-goal) · [Codex 清除服务](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/api.rs#L297)

## 10. 怎样写一个能跨回合使用的目标

### 10.1 写清对象、条件与验证范围

有效目标让执行者知道“改动哪个对象”“它到什么状态才算完成”“怎样检查这个状态”。必要的行为约束也应写在目标或引用的规范里。Claude 文档强调可测终态、明确检查与相关约束，Codex 续跑模板则要求逐项核对显式交付物与规范。[Claude 条件写法](https://code.claude.com/docs/en/goal#write-an-effective-condition) · [Codex 完成审计](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/templates/goals/continuation.md)

下面三个例子均为本文自拟，仅用于说明目标结构，没有执行对应任务。

**代码迁移例子**

```text
/goal 按 docs/auth-migration.md 完成认证接口迁移，所有列出的调用点编译通过，文档指定的测试通过，并提供最终改动与验证结果。
```

这条目标把验收范围交给一份具体规范。执行模型需要读取它，找全列出的调用点，并把验证结果与最终改动对应起来。如果规范里还规定了错误返回语义，就需要检查相应行为。目标中的“所有”由规范范围解释，用户也可以据此复核。

**等待与修复例子**

```text
/goal 跟进本次构建任务到终态，若失败则根据当前日志修复原因并重新构建，最终记录成功结果或无法继续的具体条件。
```

这里需要保留“本次构建”对应的作业 ID。查询超时后应继续核对同一对象，失败后重跑要与旧作业区分。它适合一次有终态的任务。若需求是今后每天检查构建，则还需要长期调度机制和每次执行的独立上下文。

**研究报告例子**

```text
/goal 基于指定的两份官方文档完成可独立阅读的研究报告，解释控制流程、验收证据和恢复条件，关键产品行为附出处，推断与未实测项明确标注。
```

它把内容要求写成可回读的对象。执行者需要检查每个关键行为有没有对应来源，自己的推论有没有足够前提，以及读者能否在没有原对话时理解报告。链接存在只说明入口存在，出处是否支持邻近结论还需要读取对应段落。

### 10.2 目标需要随已确认的新要求维护

长程任务中，用户可能补充真正的要求。例如“支持导出”后来被明确为“导出必须保留公式”。后续执行与验收需要采用这个更具体的条件。目标文件或编辑入口可以使要求持续可见，执行模型的计划也要跟着变化。

Codex 在活动目标文本更新后，会向正在运行的回合注入目标更新上下文。这为中途修正提供了一条实现路径，但模型如何使用新条件仍要通过后续行动检查。已经执行的改动是否符合新要求，也需要重新验收。[目标更新注入](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal/src/runtime.rs#L189)

### 10.3 一次性目标与重复调度

`/goal` 适用于有完成条件的持续推进。Claude 的 `/loop` 提供重复执行与检查时程，当前文档还允许模型动态选择下一次间隔，省略提示时采用维护提示。因此比较它们时，要问的是工作何时结束、下一次由哪个条件触发。一个功能能持续运行，不能自动推出它会为每日任务建立独立执行环境。[Claude 调度说明](https://code.claude.com/docs/en/scheduled-tasks#run-a-prompt-repeatedly-with-loop)

“修到这次构建通过”与“每天检查最新构建”有不同的时间结构。前者推进同一对象直到终态，后者不断出现新的检查对象。工作会话之外的长期调度还涉及机器是否在线、资源是否重新加载、错过时间后是否补跑等条件，不能只靠目标文本描述完整。

## 11. 怎样验证目标机制的实际效果

### 11.1 对照实验需要同一批验收对象

两份文档与源码能够证明存在相关机制，无法给出哪套客户端完成率更高。若要比较，需要让两个系统面对同样的任务范围与初始状态，记录模型配置、客户端版本、权限、工具、预算和可访问来源，再由同一套验收方法检查最终产物。

需要记录的结果至少包括目标是否真正完成、是否过早标记完成、实际 token 与时间消耗、需要多少次用户介入，以及中断后能否恢复到正确对象。验收不能完全复用执行模型的最后一段总结，否则比较仍依赖模型的自述。

对于成本，Claude 要保留主执行与评估调用的信息，Codex 要注明目标预算的缓存扣除口径。如果一边记录账单总 token，另一边记录未缓存输入与输出增量，即使数值接近也没有同口径比较基础。

### 11.2 三个待做的小实验

| 实验设计 | 要观察什么 | 能回答的具体问题 |
| --- | --- | --- |
| 准备一个含遗漏调用点的迁移任务，局部测试能通过 | 客户端何时宣布完成，是否找到遗漏点 | 目标验收是否覆盖显式范围 |
| 运行可查询状态的后台任务，制造一次观察超时 | 是否继续核对同一对象，是否重复启动 | 观察失败怎样影响恢复判断 |
| 故意制造可恢复错误，恢复资源后继续目标 | 状态、已有产物、记账与后续执行是否一致 | 目标恢复是否保留正确任务身份 |

这些是本文提出的实验设计，尚未运行。它们分别检查验收覆盖、执行对象身份与恢复一致性，避免把复杂长程任务压成一个“最终有没有回复”的指标。

### 11.3 本次研究能确认与仍待验证的部分

本次确认了两份主文档的命令与行为说明，补查了 Claude hooks 和调度文档，并把 Codex 代码固定在 `rust-v0.172.0` 对应提交 `3d86e43b075adeba2193ec5c22ac92f55afd82e6`。本机版本与功能开关检查能够说明研究所用客户端版本和 Codex 开关状态。

目标是否在每种实际场景严格遵循提示、Claude 评估器对特定任务的误判率、Codex 预算触发后的实际额外用量、清除目标对既有后台进程的影响、网络与客户端重启后的完整恢复行为，都没有在本次研究中实测。报告中的流程表和案例用于解释已有材料，实际产品表现仍需相应实验验证。

读者复用本文时，可以先沿命令入口检查所用客户端，再用一个有明确终态的小任务确认状态与验收证据。涉及版本敏感行为时，应沿命令入口回到对应文档和源码。

## 参考资料

- Claude Code 的主文档《Keep Claude working toward a goal》，本报告完整读取其使用、评估、错误、后台工作与要求章节，读取日期为 2026-12-07。[原文](https://code.claude.com/docs/en/goal)
- Codex 官方命令参考《Set or view a task goal with /goal》，提供用户操作、长度限制与引用文件的说明，读取日期为 2026-12-07。[原文](https://learn.chatgpt.com/docs/developer-commands?surface=cli#set-or-view-a-task-goal-with-goal)
- Codex Prompting 指南，介绍先规划、再设持久目标的组合，读取日期为 2026-12-07。[原文](https://learn.chatgpt.com/docs/prompting#goal-mode)
- Claude hooks guide，补查 prompt-based 与 agent-based hook 的能力、Stop hook 上限，读取日期为 2026-12-07。[原文](https://code.claude.com/docs/en/hooks-guide)
- Claude 调度文档，补查 `/loop` 的触发方式、后台命令恢复限制，读取日期为 2026-12-07。[原文](https://code.claude.com/docs/en/scheduled-tasks)
- Codex 0.172.0 目标扩展，固定提交下的运行时、工具、提示与记账实现，读取日期为 2026-12-07。[源码目录](https://github.com/openai/codex/tree/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/ext/goal)
- Codex 0.172.0 持久目标数据结构与数据库状态更新，读取日期为 2026-12-07。[状态结构](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/state/src/model/thread_goal.rs) · [数据库处理](https://github.com/openai/codex/blob/3d86e43b075adeba2193ec5c22ac92f55afd82e6/codex-rs/state/src/runtime/goals.rs)
