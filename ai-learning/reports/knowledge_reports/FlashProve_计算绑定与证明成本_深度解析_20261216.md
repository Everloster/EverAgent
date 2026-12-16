---
title: "FlashProve：可验证推理的计算绑定、形式化边界与成本"
domain: "ai-learning"
report_type: "concept_deep_dive"
status: "completed"
updated_on: "2026-12-16"
source: "Anthropic"
source_url: "https://www.anthropic.com/research/provable-inference"
source_date: "2026-11-02"
source_urls: ["https://github.com/anthropics/FlashProve", "https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf", "https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html", "https://github.com/anthropics/FlashProve/blob/main/docs/model.md", "https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md", "https://github.com/anthropics/FlashProve/blob/main/docs/what-is-not-hidden.md"]
semantic_tags: ["provable-inference", "zksnark", "formal-verification", "integer-models", "evaluation"]
---

# FlashProve：可验证推理的计算绑定、形式化边界与成本

## 概述

FlashProve 研究如何让提供者先承诺模型权重，再为指定输入与输出提交可验证证明，使客户端无需拿到权重或重跑大模型也能检查计算来源。Anthropic 文章首发于 2026-11-02；本报告以当前博客、0.16.0 研究 artifact、技术报告和 Lean 顶层声明解释保证与开销，不用后续修改日期替代首发。[Anthropic 原文](https://www.anthropic.com/research/provable-inference)

最容易误读的两点是：约 110 tok/s 是每 1024-token 窗口的 prefill 证明吞吐，exact-match 每份 proof 只检查一个输出 token；“70–95 倍”是相对普通 vLLM 的 GPU 时间开销，不是提速。[论文 §7.2](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

**提炼句：** 证明回答来自某个计算，与证明那个计算值得信任、答案符合现实，是不同的问题。

## 取景框 f(x)

**x｜问题：** 可验证推理究竟绑定了哪一个模型、哪一种数值计算和哪些输出，实际要付出什么成本？

**f｜取景框：** 分开计算声明、可信身份锚、形式化协议与实现，以及吞吐和用户等待。

**f(x)｜判断变化：** 接受 proof 前要固定可信 commitment、预期公开文件、输入与 acceptance policy；评估部署价值时要看被检查的输出范围、整批等待和 CPU 验证。不能从有效证明推断模型品牌真实、答案正确或系统已全面审计。

## 承诺、证明和验证分别绑定什么

概念性表示：提供者持有整数模型 M，以随机性 r 发布承诺 C；对输入 token ids x 与候选输出 y 产生证明 π；验证器用 C、x、y、π 检查声明。C 是 commitment，π 是 proof，这只是本报告对流程的示意，不是具体命令接口。后续 proof 应与预期的权重承诺对应，而不是让提供者每次换一个模型后仍给出“有效证明”。[原文 Our system](https://www.anthropic.com/research/provable-inference)

身份锚必须从信任的渠道获得。README 明确要求 commitment ID 不能取自正在被检查的服务器或随 proof 送来的文件；否则服务器可自行换模型再合法承诺。参数、layout、scale 三份公开文件及其中的 acceptance policy 也需由客户端保留预期版本：它们会影响函数与接受条件，当前顶层定理不把一个 commitment 自动绑定到唯一一组公开文件或 policy。文件固定在随机预言机抽取之前，还是定理的外部前提，不是验证器从文件本身就能验明的历史。[README](https://github.com/anthropics/FlashProve)、[What is proved：The commitment、Look first](https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md)

即使完全绑定了计算，它也只说明指定函数在指定输入上给出该输出，不说明答案符合现实、不遗漏安全问题，或模型经过了正确的审批。品牌权重身份与量化转换来源还需独立证据。用证明支持某次审查发生过，不等于那次审查足以判定软件安全。

## 证明的整数模型不是原始浮点模型

实现面向 Llama 4 Maverick 的 MoE 结构，以第三方公开的主要 4-bit 量化权重转换为整数模型：固定点激活、拟合的二次幂尺度、非线性查表和精确定义的舍入。整数计算近似浮点模型，不与它字面相等；证明绑定的是转换后权重与指定数值函数，不证明第三方 GGUF/量化来源或转换正确。[整数模型文档](https://github.com/anthropics/FlashProve/blob/main/docs/model.md)、[论文 §7.1](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

exact-match 要求所检查的输出是整数模型的 greedy 选择，并按最小索引打破并列最大 logit。clipped-gap policy 对 token 的 logit gap 加固定偏移 256，再约束裁剪后的总成本和超过裁剪界的 token 数；它容许由参数决定的偏差。exact-match 对应 \((C,\theta,cap)=(256,256,0)\)。`YES` 和 `WITHIN LIMITS` 表示不同的接受条件，后者不能改写成逐 token 等于整数 greedy，更不能称与原始浮点函数精确相同。[论文 §3.2](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)、[README](https://github.com/anthropics/FlashProve)

博客概述模型约 400B、每 token 激活约 17B；论文按参数文件计为 400.7B committed weights、每 token 正向使用 16.15B。作者让部分证明工作随实际路由专家变化，逐层分段、把权重放在 host memory 并流入 GPU，batch 复用承诺打开工作。但论文也注明，每请求的证明仍有覆盖全部 committed weights 的工作，不是所有成本都只按活跃参数计。这解释了单 H100 prover 的工程路径，不等于主机内存和延迟很小。[原文 Engineering](https://www.anthropic.com/research/provable-inference)、[论文 §7.8](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

## 协议的形式化保证与实现边界

Lean 的 `IsModelOutput` 定义逐位置关系：

\[
\forall j<|y|,\qquad
\operatorname{nextToken}_M(x\mathbin{\|}y_{<j})=\operatorname{some}(y_j).
\]

它要求每个输出 token 都是给定此前上下文的模型选择，但正确前缀也满足定义；空输出没有位置可检查，在这个定义中恒真。exact-match policy 的非空要求与检查范围必须另看，客户端还需自己核对预期输出长度。一个有效 proof 不能自动证明没有截短整个回答。[Lean IsModelOutput 卡片](https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html)、[What is proved：Look first](https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md)

`Sound` 给出错误接受的概率界：权重由一个固定 extractor 从 commitment 和 committer 的 hash 查询记录提取，未必就是提供者声称投入的权重，也未证明该 extractor 可计算。`SoundAndBinding` 还用同一 extractor 限制把 commitment 打开到不同权重的概率；这里的 opening 包含权重和单个随机性数值，不涵盖随意设置全部叶子盐的更一般 opening。两者都不是现实模型身份的自动认证。[Lean 声明 §1 与顶层定理卡片](https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html)

文档将 `Sound` 的误差函数近似写为 \(q/2^{124}+2^{-101}\)，`SoundAndBinding` 的误差函数则约为 \(q/2^{124}+2^{-100}\)，不能用同一个常数项替代；精确值以 Lean 定义的函数为准。q 在前者统计 committer 与 prover 的查询，在 binding 条款统计 committer 与 opener 的查询。概率取自随机预言机与对手随机性，是错误接受或错误 opening 的界，不是“128-bit 安全等级”，也不是给定一次接受为假的后验概率。公开文件、数值模型、policy 与 hash 假设都属于定理语境。[Lean The numbers](https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html)、[What is proved](https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md)

协议把 IOP 编译为依赖 hash 的非交互证明；Lean 的可执行 verifier 与 Lean 定义的 verifier 有返回相同 verdict 的定理。但实际 BLAKE2b 替代随机预言机的 soundness 仍依赖 Fiat–Shamir 启发式，命令解析 commitment、输入与输出的辅助代码也不自动被该等价定理覆盖。[Lean 导言与 executableVerifier_eq_leanVerifier](https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html)

C++ verifier、CUDA prover、编译器和硬件没有一起被该数学证明覆盖；代码测试与定理核验是不同证据。complete/zero-knowledge 的诚实 prover 是 Lean 定义，不是 CUDA 程序，其范围也不自动扩展到实际 24-request batch、所有 serving policy 和所有输出方式。本报告没有运行 Lean kernel，也没有审计完整 Lean 库或 C++/CUDA 工程。[What is proved](https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md)、[论文 §7.1](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

## 零知识不等于所有可观察信息都隐藏

所读编译后 exact-match 声明在单个 commitment、单 leaf table 和每 proof 一个 request 的范围，对最多 688,127 replies、\(2^{64}\) hash queries 给出至多 \(2^{-154}\) 的统计距离界；声明没有直接扩展到实际整体 batch。模拟器可得到公开文件及每次 request 的 prompt/output，所以这些本身不是隐藏目标。把结论扩展到每次请求时，模拟器还获知 served/refused 的一 bit；它可能依赖权重，也不证明一次拒绝正当。timing 与公开文件本身泄露的内容不在这个界内。该数学界依赖新鲜 masks 和协议的诚实 prover 定义，不能给整个部署的所有泄漏背书。[Lean 声明 §6.3 与顶层 ZK 卡片](https://github.com/anthropics/FlashProve/blob/main/lean/STATEMENTS.html)、[What is proved](https://github.com/anthropics/FlashProve/blob/main/guide/what-is-proved.md)

公开架构、尺寸、响应、时间、批次信息、拟合设置等至少十一类可见信息不是穷尽清单。项目未证明它们合起来无害，也没有对发布程序逐项完成泄漏审查。尤其是，只要程序读到的任何 tensor 在权重文件中以 8 或 16 bits 存储，文档的 weight-hiding 判断就不覆盖该 commitment 和其 proofs；程序接受这类文件时也不警告。这是输入权重的存储格式边界，不是激活位宽的判断。[What is not hidden](https://github.com/anthropics/FlashProve/blob/main/docs/what-is-not-hidden.md)

mask 丢失的工件仍可能通过验证；随机性复用或恢复/复制密钥目录导致的 use-counter rollback，也不会由验证器自动识别。验证通过检查计算关系，不能证明提供者诚实保护随机性。`-public-weights` 或公开测试 seed 更不享有默认隐藏主张，且 proof 没有标记让客户端辨认这一点。计算完整性与权重保密有不同的失效方式。[What is not hidden：Main risks、public-weights](https://github.com/anthropics/FlashProve/blob/main/docs/what-is-not-hidden.md)

## 约 110 tok/s 的分子与等待时间

当前论文 §7.2 Table 3 报告以下结果，均为作者测量；± 是三次运行的 sample standard deviation，不是置信区间：

| 量 | 当前论文结果 | 范围 |
| --- | --- | --- |
| exact-match，24-request batch 稳态吞吐 | 111.23±0.92 prefill tok/s，n=3 | 每窗口1024 tokens，每proof检查1个输出token |
| 计入启动的吞吐 | 103.60±0.84 prefill tok/s | 不等同于完整服务端到端吞吐 |
| 单请求 batch 的稳态吞吐 | 17.41±0.15 prefill tok/s | 不可套用24请求摊销结果 |
| 每请求摊销证明时间 | 9.206±0.077 s | batch间隔除以24，不是单客户端延迟 |
| 单proof大小 | 18.74–18.81MB | 对应上述1024-token窗口 |
| C++ verifier，单线程选项 | 21.14±0.03 s，n=3 | 同prover机器CPU，独立于稳态证明吞吐 |

每 batch 共计 24×1024=24,576 个 prefill tokens；9.206×24≈220.94 s，是本报告复算的整批释放间隔。论文实际从 batch 起点到释放约 220.7–225.9 s，结束时 proof 尚未经过客户端验证。博客约 223 s/110 tok/s 是概述，不能把 9 s 改写为用户约 9 s 得到已验证回答。21.14 s 的单 proof CPU 验证是另计成本；集成 middleware 还要求整批 proof 都通过后才放行，这段不在上述吞吐中，不能把单 proof 验证时间当成整批验证时间。[论文 §7.2](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

论文另测 clipped-gap 下全部输出被检查的请求：108.67±2.8 prefill tok/s，若只数被检查的输出 tokens 则为 39.1±1.0 tok/s。其请求与默认 exact-match 不同，不能从它与 111.23 的差距推断增加检查范围的成本；同请求只检查最后位置的 control 为 108.73±2.7。该组输出预先被选为满足 policy，因此全部 proof 接受也不是对任意浮点回复的接受率测量。[论文 Table 3、§7.4](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

offline commit 一次约 39 分钟，稳态吞吐排除该时间；真实服务还涉及生成、排队、proof 传输和 CPU 检查。proof 检查一个输出 token，也不代表已经检查了一个 1024-token 的完整回答。post-hoc prefill 是已知序列的并行处理，与在线自回归生成速度不同。[原文 Evaluation、Post-hoc](https://www.anthropic.com/research/provable-inference)

## 相对 vLLM 的成本为什么不能叫提速

博客的 70–95 倍是 GPU 时间开销。当前论文比较 vLLM 同时 prefill 24 窗口时约 71.4 倍，最高负载时约 93.0 倍（92.2–94.1），排除 commit、启动、exact-match 所需的实际 serving 和 CPU verify。对照为 FP8 Maverick、8×H100 的 vLLM；prover 为第三方主要 4-bit 权重转换的整数函数、1×H100 和绑定的 24 CPU cores。它是按 GPU 用量核算、跨精度与机器的比较，既不是相同精度下的墙钟倍率，也不是 prover 比普通推理快。[原文 Comparison](https://www.anthropic.com/research/provable-inference)、[论文 §7.8](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

“比先前证明系统更快”是另一个比较：它比较同类证明工作的工程进展，仍需相应模型、window、数值与硬件条件。将这两个基线混合，会把额外证明成本误写成普通模型的推理收益。

单 GPU 也需要大量 host memory。当前论文 24-request public-weight 运行中，prover 峰值约 257.1GB，container 269.7GB，不含 file cache；278.3GB 对应 64-request public batch 或 synthetic 配置，不能替代默认24的峰值。机器有 96 CPU cores、8 GPUs，运行绑定 24 cores，容器限 26 cores/463.9GB；CPU 是否专用未明确。[论文 §7.1、Appendix H.2](https://github.com/anthropics/FlashProve/blob/main/paper/paper.pdf)

## 完成了哪一种研究，尚缺哪一种验证

完整读取博客和 0.16.0 README；定向阅读技术报告 §3 的关系/policy/configuration、§7.1–7.2 的硬件与主表、§7.4 的输出选择和 §7.8 的比较，以及相关资源注释。读取整数模型的定义、公开尺度、range 和 GGUF 转换段，What is proved 文档、可见信息与 mask/counter/8/16-bit 边界；检查 Lean 声明中的 `IsModelOutput`、`Sound`、`SoundAndBinding`、编译后顶层定理与 ZK 范围。长论文与完整 Lean 库未全部通读，未运行构建、Lean、CPU verifier、GPU prover、模型质量或独立安全审计。项目 README 将当前版本标为研究 artifact、未维护且不接收贡献，不作为生产支持承诺。[README](https://github.com/anthropics/FlashProve)

可验证推理减少的是客户端对计算来源的部分信任需求；它增加了身份锚、配置管理、协议假设与证明成本。当前材料支持“大模型指定整数计算可被证明”的研究进展，距离“完整实时回答、默认权重完全保密、品牌身份和实现全面核验”仍有明确缺口。
