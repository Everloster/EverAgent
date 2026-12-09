# EverAgent

EverAgent 是个人学习与研究的公开工作台，维护报告、实验代码和知识索引，将材料转化为可独立阅读、可追溯、可复用的知识。私有设备、账号与原始私人资料不放入本仓。

## 目标

长期积累可信、有用的知识与实践：来源可查，事实与推断分开，未验证项如实标注。按任务需要选择深度与复核，不为模板、分数或流程制造额外产物。

## 入口

- **部署学习工作台**：[Agent 部署指南](apps/everagent-learning/DEPLOY.md)提供可转发的 prompt、公开仓构建步骤和报告阅读验收。
- **写作与资料**：[写作与报告指南](docs/REPORT_WORKFLOW.md)统一草稿、元数据和按需复核；需要深入研究方法时读[METHODOLOGY.md](METHODOLOGY.md)，其他指南与历史记录按[文档导航](docs/README.md)定位。
- **领域任务**：按用户意图进入对应项目并读取其`AGENTS.md`；已有内容按需检索，不默认通读整个资料库。
- **工具与交付**：需要时查`eacli --help`；公开提交用`scripts/ecommit.sh`，边界见[提交与公开安全](docs/PROTOCOL_COMMON.md)。只有用户明确要求协作时才按[协同说明](docs/AGENT_COLLABORATION.md)复用同伴，不擅自派工或改会话。
- **网页开发调试**：性能、网络/控制台与页面内存问题按[调试指南](docs/guides/BROWSER_DEBUGGING.md)使用官方 `chrome-devtools-cli` 技能；每个任务使用独立会话，实际浏览器验收与 HTTP 检查分别记录。
- **通用下载**：桌面设备上的普通文件、BT/磁力和网页媒体下载，优先建议 [Ghost Downloader 3](https://github.com/XiaoYouChR/Ghost-Downloader-3)，已安装时用 `ghd probe/add/wait`。包管理器、官方更新器、Git、模型/数据 SDK、CI 与既有脚本沿用专用链路；API 和网页读取不等同于文件下载。下载仍须核对来源、许可和 SHA-256/签名，推荐安装不等于已获得安装授权。
