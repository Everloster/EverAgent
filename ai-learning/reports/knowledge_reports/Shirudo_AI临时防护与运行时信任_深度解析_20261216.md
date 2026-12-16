---
title: "Shirudo：AI 临时防护的行为验证、签名与目标证明"
domain: "ai-learning"
report_type: "concept_deep_dive"
status: "completed"
updated_on: "2026-12-16"
source: "OpenAI"
source_url: "https://openai.com/index/introducing-shirudo"
source_date: "2026-11-23"
source_urls: ["https://isovalent.com/blog/post/cisco-openai-shirudo/", "https://docs.shirudo.dev/security/security-model.html", "https://docs.shirudo.dev/security/threat-model.html", "https://docs.shirudo.dev/operate/plan/system-requirements.html", "https://docs.shirudo.dev/start/quickstart.html", "https://github.com/shirudo-dev/shirudo"]
semantic_tags: ["runtime-security", "ebpf", "attestation", "ai-agents", "temporary-mitigation"]
---

# Shirudo：AI 临时防护的行为验证、签名与目标证明

## 概述

Shirudo 将漏洞发现与永久补丁之间的窗口，转化为可编程的临时防护问题：模型提出针对性 shield，安全团队检查攻击与正常负载，再批准将防护装入仍在运行的系统。OpenAI 与 Cisco 的文章发布于 2026-11-23；受控 Java4Shell 演示展示了给运行中的 Elasticsearch 增加 Base64 输入检查。这不是“所有 shield 都是 eBPF”的证据，也没有证明完整正常业务不受影响。[OpenAI 原文](https://openai.com/index/introducing-shirudo)、[Cisco 技术演示](https://isovalent.com/blog/post/cisco-openai-shirudo/)

**提炼句：** 防护代码能生成，部署内容能验明，漏洞是否真正被堵住仍需要独立的行为证据。

本报告对照运行时安全模型、VM 入门和 Java 防护源码，解释不同保证的边界；不在本机部署防护，也未执行漏洞攻击或正常负载实验。

## 取景框 f(x)

**x｜问题：** AI 生成的临时防护，凭什么进入生产系统，又凭什么相信它既挡住攻击又保留服务？

**f｜取景框：** 把策略的行为正确性、程序运行安全、发布授权和目标状态真实性分开。

**f(x)｜判断变化：** 一次攻击被拒绝只能支持特定防护规则；签名、eBPF verifier 与 TPM 的证据必须分别对应各自问题。批准上线还需正常请求、覆盖范围、回滚与服务质量的依据，不能从一个绿色状态概括全部保证。

## 临时 shield 的对象与完成线

永久补丁修改受影响软件本身；临时 shield 可以在相关路径前加入限制，缩短等待补丁时的暴露窗口。它的价值来自更小、更快的变更，也因此可能只覆盖一部分调用路径。将所有相关系统补到持久修复版本，仍是另外一项任务。[OpenAI 原文](https://openai.com/index/introducing-shirudo)

阻断一个系统操作过于粗糙，因为合法请求也可能需要它。更细的规则要识别容易触发漏洞的输入或上下文，再限定动作。模型生成代码提高了候选规则的表达能力，同时把审核问题从“政策配置能否表达”延伸到“程序实际在什么条件下执行”。文章描述的闭环是发现、生成、验证与安全团队批准；不应把愿景中的自动学习和大规模防御说成已经经过生产验证。[Cisco 原文](https://isovalent.com/blog/post/cisco-openai-shirudo/)

本报告认为，临时防护的验收至少有两条相互独立的线：攻击样本在受保护路径被拒绝；正常业务在相同部署条件下仍可用。两条都成立，也只支持已测输入、路径和版本，不能直接推广到所有漏洞变体。

## 从代码到运行时：三种验证分别解决什么

Shirudo 的 eBPF 路径在 Linux 的特定执行位置运行小程序。其签名加载器、内核限制和测量机制尝试约束谁能装入或改变防护。安全模型明确要求项目内核补丁、签名加载 ABI、BPF LSM、可信启动和 TPM 2.0 等部署前提；内核发行版本号本身也不足以证明所需 ABI 和补丁齐备。[安全模型](https://docs.shirudo.dev/security/security-model.html)、[系统要求](https://docs.shirudo.dev/operate/plan/system-requirements.html#target-kernel)

| 机制 | 可以支持的判断 | 不能单独支持的判断 |
| --- | --- | --- |
| 密码签名 | 工件来自被信任密钥的授权、字节未被篡改 | 防护逻辑正确，签名者判断无误 |
| eBPF verifier | 程序满足内核验证器的运行安全规则 | 所有攻击都被阻断，正常业务无损 |
| TPM 证明 | 由指定 TPM 签出的测量证据与预期状态匹配 | 工件语义正确，应用没有其他漏洞 |

上述区分依据官方安全模型；“可以支持”还取决于其明确前提。签名者签过的错误工件仍可能被加载，验证器不负责证明漏洞规则完整，TPM 也不理解某条 Java 或 eBPF 规则是否满足业务意图。[安全模型](https://docs.shirudo.dev/security/security-model.html)

## Java4Shell 演示：实际加在什么位置

这里的 Java4Shell 指项目 README 所述 CVE-2026-114938：Java Base64 解码的 x64 AVX-512 尾部下溢问题，不是 Log4Shell。Java package 使用字节码 instrumentation，在 `java.util.Base64$Decoder.decode0` 前插入 `GuardCheck`；检查类通过嵌套 jar 加入 bootstrap loader。源码会核对目标方法签名、可修改性和重新转换能力；构建要求 JDK 24 或以上，不代表对任意目标 JVM 已证明兼容。[固定版本 README](https://github.com/shirudo-dev/shirudo/blob/b469b137f626e99d9bfcacb2bb2d838b18e20dc7/upatches/java-base64/README.md)、[Agent 源码](https://github.com/shirudo-dev/shirudo/blob/b469b137f626e99d9bfcacb2bb2d838b18e20dc7/upatches/java-base64/src/com/shirudo/base64guard/Base64GuardAgent.java)

当前包有两条入口：通过 `-javaagent` 在 JVM 启动时加载，进入 `premain`；手动执行 `java -jar java-base64.jar <pid>`，通过 Attach API 进入已有 JVM 的 `agentmain`。两者调用同一个安装逻辑。启动入口依赖 systemd 用户管理器读取 `/run/environment.d/shirudo.conf` 中的 `JAVA_TOOL_OPTIONS`：早于 upatch 加载而启动的用户管理器，重启前仍可能启动不带 agent 的 JVM；其他环境文件也能覆盖该选项。手动动态附加则适用于不读取这份配置的已有或容器内 JVM，需要逐个确认附加成功。[README](https://github.com/shirudo-dev/shirudo/blob/b469b137f626e99d9bfcacb2bb2d838b18e20dc7/upatches/java-base64/README.md)、[Agent 源码](https://github.com/shirudo-dev/shirudo/blob/b469b137f626e99d9bfcacb2bb2d838b18e20dc7/upatches/java-base64/src/com/shirudo/base64guard/Base64GuardAgent.java)、[威胁模型 R24](https://docs.shirudo.dev/security/threat-model.html#residual-risks)

防护检查 `decode0` 的输入切片 `[sp, sl)`，长度是 `sl - sp`，不是必然等于整个字节数组长度。它拒绝一种具体形状：非 MIME、切片长度至少 65、长度模 64 的余数为 1–3、有 1–2 个尾部 `=` padding、padding 不超过余数，且 `[sp, sl-padding)` 符合所选标准或 URL-safe Base64 字母表。匹配时抛出 `IllegalArgumentException`，诊断日志记录长度、padding、余数与字母表，不输出输入字节。源码没有运行时 CPU 特性判断；规则按输入形状执行。未匹配时检查返回，原解码路径继续，这不证明其他输入全部安全，也不证明正常输入的结果和性能完全不变。[GuardCheck 源码](https://github.com/shirudo-dev/shirudo/blob/b469b137f626e99d9bfcacb2bb2d838b18e20dc7/upatches/java-base64/src/com/shirudo/base64guard/GuardCheck.java)

Cisco 用 Elasticsearch 9.5.5 做受控演示；其 2026-11-18 日志展示 guard 安装，以及 `length=65, padding=1, remainder=1, alphabet=standard` 的候选输入被拒绝，文章称攻击失败、服务继续运行。日志能支持该演示进程安装了 guard 并命中特定输入；文章没有给出覆盖全部正常请求的测试集、吞吐与尾延迟对照，也未给出可与本报告固定提交核对的演示源码版本。因此“继续运行”不足以证明业务无损，当前源码分析也不能替代当时演示的独立复现。[Cisco 演示](https://isovalent.com/blog/post/cisco-openai-shirudo/)

Java upatch 的签名由用户态验证，防护逻辑执行在 JVM 内；它不经过 eBPF verifier 的那套程序检查。签名与 TPM 对包及加载状态的证据，也不能独立证明每个目标 JVM 都已插入这段检查。应用覆盖需要结合进程启动方式、实际 agent 加载和目标方法的行为核验。[项目 README](https://github.com/shirudo-dev/shirudo)、[威胁模型 R24](https://docs.shirudo.dev/security/threat-model.html#residual-risks)

## TPM 的关键：必须知道自己要验什么

VM quickstart 以一个挂在 `do_nanosleep` 上、返回 0 且不做防护的测试程序，展示构建、签名、加载、测量和卸载。加载与卸载都会扩展测量状态，卸载不会简单把状态退回启动值。这个 VM 使用软件 TPM，并由 QEMU 直接启动内核与 initrd，未通过签名 UKI 记录 PCR 11 的启动阶段测量；它演示交付链，不能证明生产硬件信任和完整启动链，也不是有效漏洞防护实验。[VM 入门](https://docs.shirudo.dev/start/quickstart.html)

远端验证要核对新鲜 nonce、TPM 签名、证明密钥与目标绑定、事件记录重放、预期加载状态及批准配置。仅检查证据内部自带的 key name，不能识别“这就是我期望的那台目标”。入门页自己提示该简化步骤并未完成真实目标身份绑定，且配置批准仍需额外预期参数。[VM 入门](https://docs.shirudo.dev/start/quickstart.html)、[安全模型](https://docs.shirudo.dev/security/security-model.html)

同样，`status` 和拒绝计数主要是目标自己的陈述；不是所有拒绝都增加计数，未计数不能推断没有尝试。TPM 签过的部分才构成相应测量证据，证据真实仍要与已知好状态比较。[安全模型](https://docs.shirudo.dev/security/security-model.html) 本报告认为，错误预期状态也可能“匹配成功”，所以证明的质量还取决于操作者建立和保管基准的方式。

## root、应用与部署假设的边界

官方模型主要针对没有签名密钥的目标 root，试图阻止它直接改变受保护的 BPF 链路和状态。但 root 仍可执行 runtime 的命令接口，包括加载可信密钥曾签过的工件，或应用已经发布、名称与 payload 匹配的卸载指令；相应加载集合变化会被测量。测量记录支持发现状态改变，并不阻止这些获授权的操作。可信内核、启动链和操作者密钥等被破坏，是另外的威胁层。[安全模型](https://docs.shirudo.dev/security/security-model.html)、[威胁模型 R1、R2](https://docs.shirudo.dev/security/threat-model.html#residual-risks)

Java upatch 是应用内的缓解措施，root 可以启动未带 agent 的 JVM，应用也可能撤销 JVM 内的防护。它不具有相同的 root 安全边界。项目 threat model 的 R24 将这种限制单列；把 Java 演示与内核链路保护叠成一个无条件的保证，会改变原技术结论。[威胁模型 R24](https://docs.shirudo.dev/security/threat-model.html#residual-risks)

项目处于 pre-release；`init` 的前置检查只覆盖部分部署假设，不能替代对完整内核配置与启动链的核验。[项目 README](https://github.com/shirudo-dev/shirudo)、[安全模型](https://docs.shirudo.dev/security/security-model.html) 规模部署还需核对目标版本、覆盖、误拦、延迟、密钥管理和恢复。这里是由现有证据推出的验收问题，未宣称已经完成这些实验。

## 材料范围与后续问题

已完整阅读 OpenAI 与 Cisco 主文、项目 README、VM quickstart、短安全模型以及 Java README 和两份 Java 源码；长 threat model 读取安全目标、部署假设、R1/R2 命令边界、R24 应用内缓解和 U10 前置检查缺口，system requirements 读取内核、TPM 与目标用户态要求。Java 源码固定在 `b469b137f626e99d9bfcacb2bb2d838b18e20dc7`，并通过 GitHub 目录树及原文件核对实际路径；在线文档以 2026-12-16 读取内容为准，不推定与 11 月演示版本相同。未构建、附加进程、启动 VM、执行攻击或跑性能测试。

值得继续验证的是：guard 对正常解码行为的覆盖是否足够；未经过该方法的路径有哪些；可信状态能否绑定真实目标和批准配置；永久补丁上线后如何退掉临时防护。这些缺口使“可生成、可授权、可测量”与“可放心用于特定服务”保持不同的完成线。
