# wshobson Agents：独立项目分析

[wshobson/agents](https://github.com/wshobson/agents/tree/46891e7e60da0e52baf1050b7b6391b64e84c6d9)，固定提交 `46891e7e60da0e52baf1050b7b6391b64e84c6d9`，快照日期 2026-10-09。

此仓库是一套跨 Claude Code、Codex、Cursor、OpenCode、Copilot、Antigravity 与 Pi 的插件源码和 adapter。固定 README.md:6-8 统计 94 插件（92 本地、2 外部）、202 Agents、184 Skills、105 Commands；这些数字是整个集合，不是安全专用数量。
核心结构为 `plugins/` 下按领域组织 agents、skills、commands、hooks/MCP 配置；原生 registry 指向源码，adapter 为不同 harness 生成 TOML、技能或提示模板（README.md:119-125）。安装路由直接影响可用组件。
输入可以是源码、二进制/固件、协议样本、威胁模型或开发任务；输出由对应组件决定。逆向分支有 reverse-engineer、firmware-analyst、malware-analyst 三类 Agent，以及二进制分析、反逆向、内存取证、协议逆向 Skills。安全扫描分支有审计与威胁建模 Agent、SAST/依赖/加固 Commands 和 STRIDE 等 Skills。
纯文件阅读无需模型 API。adapter 安装依赖 uv/Python 3.12+ 和目标客户端；gh skill 接口要求相应 GitHub CLI 版本。真正分析仍依赖目标工具；prompt 定义不能替代沙箱或反编译器。
README.md:143 明确 LLM judge 与 Monte Carlo 评估是实验性，不能以分数证明项目任务成功。外部 marketplace 项目及其服务不会因保存本仓库而自动包含；README.md:159 甚至记录部分外部托管服务已关闭，需按快照看边界。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
