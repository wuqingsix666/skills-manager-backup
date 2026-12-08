# Gitleaks 原始工具调用

本文件针对固定提交 `b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
gitleaks version
gitleaks git --help
gitleaks dir --help
gitleaks git --redact --report-format json --report-path E:/analysis/leaks-history.json E:/source/repo
```
最后一项读取本地Git历史并创建报告；不改提交或使用发现的令牌。报告仍按敏感文件处理，--redact帮助明确覆盖日志/stdout，不据此保证所有导出字段自动脱敏。

## 参数与版本
`git`、`dir`（files/directory别名）、`stdin`是当前扫描入口。`--log-opts`限制Git范围；`--config`配置；`--baseline-path`抑制已有发现；`--redact`、`--report-format`、`--report-path`控制输出；`--max-archive-depth`/`--max-decode-depth`默认0。
`detect`/`protect`自v8.19被弃用且在help隐藏，不为新技能首选。`--exit-code`默认发现泄露返回1，需区别发现与运行错误。

## 证据
README.md:117–163完整帮助；166–189命令/弃用说明；191–206baseline；213–236配置优先级；238起规则继承/allowlist配置。完整默认规则与配置在原仓archive中保留。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

