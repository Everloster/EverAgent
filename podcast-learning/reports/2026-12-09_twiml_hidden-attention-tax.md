---
title: "视频生成的注意力成本：从全局比较到手机上的 MobileWan"
domain: "podcast-learning"
report_type: "episode_summary"
source: "TWIML 全期音频、Qualcomm 项目页与关联论文"
source_url: "https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation"
source_published_on: "2026-12-08"
show: "The TWIML AI Podcast"
guest: "Mohsen Ghafoorian"
status: "completed"
updated_on: "2026-12-15"
report_depth: "deep"
reader_contract: "standalone"
transcript_visibility: "private"
transcript_path: null
polished_transcript_path: null
transcript_source_ref: "sha256:0f7fb4864a2ad95a949b94705e80014c92865d2cdac57bdda031f4681e048fd5"
transcript_audit_path: "reports/transcripts/2026-12-09_twiml_hidden-attention-tax.audit.json"
transcript_segments: 13
duration_seconds: 3816
semantic_tags: ["video-diffusion", "attention", "mobile-inference", "distillation", "vbench", "edge-computing"]
---

# 视频生成的注意力成本：从全局比较到手机上的 MobileWan

## 概述

这期讨论的 attention 是模型内部的自注意力计算。视频增加时间维，潜空间 token 变多；全局 attention 要让每个 token 与所有 token 比较，成本随长度平方增长。Qualcomm AI Research 的 Mohsen Ghafoorian 围绕两个问题展开：怎样改造已有高质量模型，避免重新承担完整预训练；怎样让模型在手机的内存、算力和温控条件下运行。[节目原页](https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation)

访谈的研究路线包括 attention surgery、金字塔生成、异质路由、SQuad 和 recurrent hybrid attention。它们探索不同的效率与质量取舍；MobileWan 选择递归混合 attention，再结合头剪枝、采样步蒸馏和 VAE 解码优化。结果支持“较大模型也能在手机运行”，但不能据此宣布实时交互、物理一致性和长视频问题已经解决。

**提炼句：** 视频效率的关键，是保留必要的信息交换，同时减少不必要的比较、去噪迭代和中间状态。这是本文提炼。

## 取景框 f(x)

**x｜问题：** 为什么一个能生成好视频的模型，仍难以在手机上成为可用的产品？

**f｜嘉宾视角：** 从“模型有多大”转向“信息以什么粒度交换，状态如何保存，哪些阶段值得花计算”，同时用人类感知检验节省是否破坏了结果。

**f(x)｜判断变化：** 参数量、attention FLOPs、端到端时间和质量要分别比较。优化须面对实际瓶颈：计算减少却仍内存溢出，不能算手机部署成功；自动评分相近却运动失真，也不能算质量保持。

## 平方成本来自 token 的两两比较

视频通常先经 VAE 压缩，再将潜表示变成时空 token，交给 diffusion transformer（DiT）多次去噪。VAE 压缩降低数量，却没有消除全局比较：长度 N 的序列仍对应约 N² 个 attention 配对，且这些操作在多个层与多次模型求值中重复。

约 15–20 分钟，嘉宾估计 Wan 14B 在所讨论配置中超过 86% 的计算用于 self-attention；这不是所有视频模型的固定占比。保持分辨率、帧率和压缩方式，将 5 秒扩展到 30 秒，token 约增加 6 倍，attention 的平方项约增加 36 倍。它不能直接推出总延迟或耗电也增加 36 倍：其他算子、硬件利用率、分块方式与内存访问会改变总量。

一个自拟计算说明数量级：N=30,000 时，N²=9 亿次配对；若只将长度减半，该项变成 2.25 亿。这是配对数量，不包含维度、层数或采样次数，不能作为实际 FLOPs 测量。视频的任务难度也随时间增加：模型还要维持角色、运动、物理关系与镜头控制。

## 改造已有模型，保留预训练积累

[Attention Surgery 项目](https://qualcomm-ai-research.github.io/attention-surgery/)从 Wan2.1 **1.3B** 出发，用蒸馏将已有 attention 改成更高效的形式。页面报告训练少于 0.4K GPU-hours，在同一评测管线中 VBench 为 83.21，对照为 83.10。这里的 GPU-hours 是改造训练成本，不是从零训练整个模型的成本；也不能移植为 Wan14B 的实验结果。

约 20–25 分钟，主持人把 surgery 理解为获得更小模型，嘉宾立即补充：参数量可以基本保持，变化的是内部计算。这个纠正贯穿全期。已有权重含有昂贵训练积累的知识，研究任务是让学生学会用不同通信结构产生相近结果。

[PyramidalWan](https://qualcomm-ai-research.github.io/PyramidalWan/)利用去噪阶段的差异：噪声高时以较少 token 处理粗结构，后期再恢复细节。项目的 Wan2.1-1.3B 方案使用三个时空分辨率阶段，并比较不同教师与步蒸馏方式。改变分辨率时需要相应的噪声与转移规则，不能把普通模型输入随意缩小后当作同一生成过程。

嘉宾还讨论较远历史的粗粒度表示。这个直觉与“噪声阶段的金字塔”相关，但不是每种金字塔设计都自动获得无限长、一致的自回归生成。项目也明确展示：相近的 VBench 总分仍可能伴随创造性、可控性或视觉风格损失。

## 三种减少比较的路线，保留不同信息

**异质 attention** 按 token 的去噪困难程度分配计算。手指等细节可能需要全局信息，较容易区域可走局部路径。嘉宾说约 20% token 使用全局 attention，80% 使用局部 attention；它是实验中的路由比例，不是固定判定“天空永远容易”。[HetA-DiT 的官方摘要](https://arxiv.org/abs/2609.31050)进一步说明：使用前一去噪步的 uncertainty 预测，跨头、跨块复用，避免再做一次额外 Transformer 求值。当前 v2 报告 attention 最多 3.78×、block 最多 2.23×；完整去噪最高 2.06×包含组合运行时推算，不能全部称为端到端手机实测。

**SQuad** 在较小窗口内进行完整 attention，再让窗口通过压缩表示交换信息，形成约 N√N 的复杂度。它保留比单一摘要更丰富的层次通信。[项目页](https://qualcomm-ai-research.github.io/squad/)报告约 67× attention FLOPs 改善、11× attention 延迟改善，但端到端 DiT 约 2×，且另有从 100 NFE 降至 6 的蒸馏方案。这组差异直接说明局部算子与整体系统的收益不能混用，亦不应将其与 MobileWan 的 3 步配置合成一个结果。

**ReHyAt** 让近处 token 保留更精细的 softmax attention，远处历史进入 linear attention 的递归状态。嘉宾用会议白板类比摘要：大家不再逐一交流，而是读取共同记录；成本下降，但有限记录可能丢掉细节。递归形式按新块和旧状态产生输出，再更新状态。[ReHyAt 项目](https://qualcomm-ai-research.github.io/rehyat/)展示低成本改造 Wan2.1-1.3B；所谓常内存指 attention 状态，不表示所有输出、解码、调度和任意长度视频的总内存永远不变。

三者是不同选择。SQuad 的次平方复杂度也不同于线性；访谈中把其他方案概括成较小斜率的平方增长，是口头简化，不能覆盖所有方法的严格复杂度。

## MobileWan 为什么选择递归结构

约 30–45 分钟，嘉宾将注意力研究落到手机。仅降低计算系数，长序列的中间状态仍可能超出内存；分块递归把远处历史压缩为固定大小状态，更符合设备约束。随后还有三项配套工作：

- **头剪枝：** 学习共同优化的 per-head gates，再形成推理时的静态结构。独立衡量每个头可能忽略互补：去掉 A 时 B 能替代，去掉 B 时 A 能替代，但两者都去掉会出问题。
- **步蒸馏：** 用 distribution matching 等方法让少量大步接近教师分布。100 NFE 到 3 NFE 的次数比约 33.3，并不自动是总延迟倍数。
- **VAE 解码：** 将昂贵时域操作改成更设备友好的形式，同时用时间偏移的信息保留邻帧联系。原转写先说“2D 卷积”，随后又说“转成 2D”，存在冲突；本文依论文方法说明其 3D 到 2D 的改造，私有稿保留疑点。

[MobileWan 论文 v1 的结果表](https://arxiv.org/html/2607.06173v1)中，Wan2.2-5B 的原 DiT 在 Snapdragon 8 Gen5 NPU 上内存溢出；剪枝后仍溢出；加入递归蒸馏后，单次 NFE 为 6.6 秒、RAM 9.9GB、MHSA 状态约 0.1GB。这里 **6.6 秒是一次模型求值**，不能当作完整视频生成时间。

## 同一个“20 秒”，必须保留版本与硬件

| 来源 | 条件与数字 | 可以支持的结论 |
| --- | --- | --- |
| 全期访谈约 40–45 分钟 | 5B，W8A8 约20秒；W8A16约70秒 | 嘉宾当时对两种量化路线的披露，不是统一硬件基准 |
| 论文 v1 表8 | Gen5 NPU；优化 DiT 每NFE 6.6秒，9.9GB RAM | 单步运行与内存可行性，不能直接外推总链路 |
| [当前项目页](https://qualcomm-ai-research.github.io/MobileWan/) | Gen6，W8A16；5秒、480×832、16FPS；端到端20秒 | 此版本指定配置的项目方结果，本文未实机复现 |
| 论文质量消融 | VBench 83.12 → 83.16 → 82.75 → 84.03 → 83.79 | 浮点模型各优化阶段的评分，不是量化手机视频质量的独立证明 |

项目页的更新不能倒写成嘉宾当时说的是 Gen6，也不能用一个版本的质量、另一个版本的速度拼成统一实验。[arXiv 正式记录](https://arxiv.org/abs/2607.06173)列 v1 为2026-07-07、v2为2026-07-26；本次 v1 HTML 页眉另显示2025-11-06，元数据存在冲突。本文将结果明确绑定所读 v1 表格，日期采用正式记录，不据页眉重写研究史。

以20秒生成5秒视频，生成时间／视频时长为 **4**。它展示端侧离线生成进展，不是实时交互已经成立；首帧响应、连续输出、用户动作到画面更新，还需要另一套测量。

## 自动评分保持，不等于人认为同样好

约 45–55 分钟，嘉宾指出 optical-flow 动态度可能奖励不自然的跳变；将视频中段倒放，也可能没有显著破坏部分自动评分。他据此主张随机呈现、隐藏方法标签的人类偏好比较。这是研究者的观察，不意味着所有视频基准完全失效；不同指标仍能发现不同缺陷。

论文 v1 表6的三桶结果值得完整保留：与微调 Wan2.2-5B 的 **498 对**比较，MobileWan获胜22%、无偏好25%、基线获胜53%；与 Neodragon 的 **361 对**比较，则为80%、11%、9%，合计859对。498＋361＝859，可直接复算；对数不等于独立评审人数。

访谈说“超过50%的情形相同或更好”，但所读论文对 Wan 的22＋25＝**47%**，不支持这一精确措辞。对 Neodragon 的80%也不能称为击败 Wan 的胜率。质量消融中总分改善，与人类对 Wan 的偏好落后可以同时成立：两种评估没有在衡量完全相同的东西。

实际选模型时，需要分别问：画面是否清晰，动作是否连贯，物理是否可信，prompt 是否满足；综合二选一还会受展示方式与样本分布影响。本文未重跑 VBench，也未做新的盲测。

## 端侧的商业想象仍需要成本账本

节目开头谈广告、社交内容与世界模型；末尾讨论先在手机迭代构图、再交云端精修，以及跨设备分摊计算的可能。这些用例适合连接研究方向，但手机能力增长并不保证多设备调度、隐私、传输和持续散热问题已经解决。

“50亿手机×每台3 TFLOP/s≈15 ZFLOP/s”在假设下算术成立，但不同设备、精度、在线率与功耗条件不同，不能等同15 ZFLOP/s可连续调度的服务容量，更不能直接证明与全部数据中心等价。

节目给出的“5秒720p耗57–115Wh”缺少可复核的完整模型、硬件和测量配置，本文保留为嘉宾转述的估计，不将空气炸锅类比升级为能耗实测。TikTok 的13亿条标记视频、Sora 下架与成本因果，也没有在本报告独立核验。将推理移到用户设备改变谁支付计算费用，是否节能仍需完整系统测量。

值得继续研究的具体问题是：相同输出要求下，量化手机版的人类偏好差多少？连续生成时热降频怎样影响尾部延迟？递归摘要在哪些场景失去长期身份信息？这些问题比单看参数量更接近部署判断。

## 来源与阅读范围

本报告读取完整约63分35秒、13块原转写和全篇忠实润色，覆盖需求、经济与环境讨论、attention路线、MobileWan、评测及端云展望。关联资料完整读取上述六个项目页，并针对性读取 MobileWan 的量化、消融、效率与人类评价部分、HetA-DiT 的方法说明和正式摘要；没有宣称精读全部引用论文、训练模型或复现设备性能。

[官网](https://twimlai.com/podcast/twimlai/hidden-attention-tax-ai-video-generation)日期为2026-12-08，官方RSS记录为2026-12-08T22:54:00Z，换算北京时间是12月9日，故文件名采用9日，来源日期保留8日。HetA v1 HTML标题、年份与正文身份冲突，正式arXiv记录与节目链接一致；本文明确采用正式摘要和可匹配的方法内容，不使用冲突页眉作为出版证据。

原生服务 `needs_review` 保留：332条零时长对齐、最长3次相同短词；全文和首尾已审查，末词距媒体结束约9.354秒，尾部声学内容未独立播放核验。全期处理与格式通过不证明逐词准确。完整转写及润色只在私有位置保存。[格式收据](./transcripts/2026-12-09_twiml_hidden-attention-tax.audit.json)、[审查范围](./transcripts/2026-12-09_twiml_hidden-attention-tax.worker-audit.json)
