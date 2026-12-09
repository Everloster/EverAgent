# EverAgent 文档导航

共享规范放在本目录，操作指南放在 `guides/`，有日期的验证记录放在 `records/`，旧规则与历史资料放在 `archive/`。研究报告、代码实验和领域 Wiki 留在各自领域目录。

## 共享规范

| 要做什么 | 入口 |
|---|---|
| 判断来源、证据与研究范围 | [研究方法论](../METHODOLOGY.md) |
| 写报告、填写元数据、说明状态与复核范围 | [写作与报告指南](REPORT_WORKFLOW.md) |
| 维护入口、技能与知识的职责 | [Context 按需维护](CONTEXT_ENGINEERING.md) |
| 提交公开内容 | [提交与公开安全](PROTOCOL_COMMON.md) |
| 核对身份、会话与薄脚本契约 | [身份与会话](AGENT_SESSION.md) |
| 用户明确要求 Agent 协作 | [协同说明](AGENT_COLLABORATION.md) |
| 核查旧评分与证据合同 | [可选严格审查](REPORT_QUALITY_GATE.md) |

## 操作指南

- [构建 Personal Context](guides/PERSONAL_CONTEXT.md)
- [阅读偏好与编辑样例](guides/WRITING_EXAMPLES.md)
- [工作区搭建](guides/WORKSPACE_SETUP.md)
- [网页开发调试](guides/BROWSER_DEBUGGING.md)：独立 Chrome 会话、网络/控制台与性能排障。
- [项目本地 Git 钩子](guides/PROJECT_HOOKS.md)
- [有界 Harness 改进实验](guides/HARNESS_EXPERIMENTS.md)

## 记录、归档与资源

- [验证记录](records/README.md)：学习与实践证据、报告修订试点、审计和 Context 实验快照，按各自日期理解。
- [历史归档](archive/)：旧规则、手工变更记录和旧媒体；领域历史资料保存在各领域的 `archive/`。
- [媒体说明](assets/README.md)：公开配图、动画及来源。
- [外部科学技能来源](external-skills/scientific-agent-skills/UPSTREAM.md)：按需使用的第三方参考材料。

## 生成视图

[报告索引](REPORT_INDEX.md)和根 README 的自动区块由报告 frontmatter 生成，按需使用 `scripts/edocs.sh index --write` 更新。[播客产物清单](PODCAST_MANIFEST.json)由既有脚本按需生成。[播客清单](../podcast-learning/PODCAST_UPDATES.md)和[技术博客清单](../web-surfing/TECH_BLOG_UPDATES.md)仍由各自领域维护。报告状态以原文件为准；MAP 记录主题覆盖与缺口，避免重复维护逐篇完成台账。

[REPORT_METADATA.md](REPORT_METADATA.md)保留为现有生成器的兼容入口，元数据规范统一见[报告指南](REPORT_WORKFLOW.md#元数据)。
