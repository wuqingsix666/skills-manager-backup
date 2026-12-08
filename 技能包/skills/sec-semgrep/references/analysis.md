# Semgrep 独立分析

## 核心与架构

Semgrep 用贴近代码的结构化模式和污点规则做静态分析，适合定制审计查询与开发守护。CE 与 AppSec Platform/Pro engine、Supply Chain、Secrets 产品能力有明确差异。

仓库组合分析引擎与 CLI，YAML 规则控制匹配，输出发现供 CI/IDE消费；cli/src/semgrep/mcp 有原生 MCP 服务与工具。某些 schema/规则/平台查询会联网，即使本地 MCP 也不能统称离线。

## 输入输出

输入为源码路径/代码内容、语言、规则配置与可选平台身份；输出 findings JSON/SARIF/文本、规则验证和诊断。匹配是潜在问题证据，需结合可达性/输入控制/净化逻辑复核。

## 运行依赖与版本

需要对应平台 Semgrep CLI/引擎和规则。Pro engine/付费规则/平台凭据不由源码 archive 自动提供；Registry 配置会下载规则，云产品能力不能说成 CE 默认能力。

## 适用性与限制

README 明确 CE 会遗漏跨函数/文件问题；忽略文件、语言支持、超时和解析错误影响覆盖。--config=auto/Registry 与本地配置的隐私/联网行为不同。MCP tools 随 transport 与 hosted 模式裁剪。

## 原始证据

固定提交：`38a67a7eaf724fc266bf96e5705742bff8589775`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/README.md)
- [cli/src/semgrep/mcp/README.md](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/cli/src/semgrep/mcp/README.md)
- [cli/src/semgrep/mcp/server.py](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/cli/src/semgrep/mcp/server.py)

