# 网页开发调试

学习工作台与其他本仓网页的性能、网络/控制台、页面内存问题，可按需使用官方 Chrome DevTools CLI。常规网页浏览继续使用当前可用的浏览器工具；本工具提供独立的开发调试会话。

准备已有 Node 和 Chrome，安装匹配的包与官方 `chrome-devtools-cli` 技能。当前验证版本为 `chrome-devtools-mcp@1.15.0`，技能使用对应的发布提交；升级时同时更新两者。项目不增加 npm 依赖、不读取相邻私仓，也不要求设备网或 eacli 在线。

```sh
npm install --global chrome-devtools-mcp@1.15.0 --no-audit --no-fund
chrome-devtools --version
```

## 隔离会话与真实入口

在本仓根目录启动；学习工作台按[部署指南](../../apps/everagent-learning/DEPLOY.md)先运行。每个任务生成自己的 UUID，整个任务用同一 ID，不连接现有浏览器实例。

```sh
export CHROME_DEVTOOLS_SESSION_ID="$(node -p 'require("node:crypto").randomUUID()')"
chrome-devtools start --headless=true --isolated=true --usageStatistics=false --performanceCrux=false --idleTimeout=30m --workspace "$PWD"
chrome-devtools new_page "http://127.0.0.1:4173/dashboard"
chrome-devtools list_pages --output-format=json
```

Windows PowerShell 使用 `$env:CHROME_DEVTOOLS_SESSION_ID = [guid]::NewGuid().ToString()`，命令名使用 `chrome-devtools.cmd`。不同任务使用不同 ID。需要仓外输出目录时，将它作为额外 `--workspace` 传入。

从返回的 `pages` 选择真实 ID。下方的 `2` 是示例，必须替换：

```sh
chrome-devtools take_snapshot 2 --output-format=json
chrome-devtools list_console_messages 2 --output-format=json
chrome-devtools list_network_requests 2 --output-format=json
chrome-devtools performance_start_trace 2 --reload=true --autoStop=false
chrome-devtools performance_stop_trace 2 --filePath ./trace.json.gz
chrome-devtools stop
chrome-devtools status
```

CLI JSON 是结构化对象，快照为 `snapshot` 树。按当前页面的元素 ID 操作；更改页面后重新观察。对照真实 DOM、请求与 console 定位问题，再验证最小修复。

学习工作台的浏览器验收覆盖搜索、一篇完整报告、相对图片、脚注往返、窄屏、继续阅读和两张速看表。HTTP 成功不代表这些用户流程都已通过；未验证项如实记录。截图保存只是证据，不代表已经审图。只使用本次隔离浏览器的公开内容，不把私人登录态、会话或原始材料写进公开仓。

收尾只停止本任务 session，不停止默认共享 daemon 或他人的浏览器。Trace、截图和堆快照先保存在本任务拥有的临时/状态目录；长期结论回到对应应用说明，公开证据先核对内容。

来源：[官方 CLI 文档](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/73a2583e5c78860e73e3ec23f30a75463643a307/docs/cli.md)、[官方 CLI 技能](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/73a2583e5c78860e73e3ec23f30a75463643a307/skills/chrome-devtools-cli/SKILL.md)。
