# OWASP Amass：项目分析

## 定位与能力范围

固定提交下的 Amass 资产发现与关系数据适配，覆盖 amass 的 assoc、engine、enum、subs、track、viz 以及独立 oam_* 命令。

## 架构与核心流程

当前工程将 collection engine 与枚举/关联/导出客户端分离，cmd/amass/main.go 路由子命令，internal/*/cli.go 定义各自参数，engine/api 与 docs/swagger.yaml 描述服务接口。不能套用旧版单进程与 INI 配置假设。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 根域/IP/ASN/组织范围、YAML config、engine 连接定义、既有资产/关联/跟踪输出。 |
| 输出 | 资产关系图说明、当前命令/配置适配表、来源覆盖、变化差异及归属待确认项。 |

## 依赖与适配

Go 与工程模块；collection engine、存储和 API 提供方是运行依赖。官方扩展文档在独立 owasp-amass/docs。

## 适用与限制

新旧主版本架构与参数不同。域名/IP/ASN 关联不自动证明所有权；-passive 已废弃且 passive 是默认；-timeout 在 enum 中是无进展分钟数，不是 HTTP 秒数。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（35 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/README.md)。
- [go.mod](evidence/go.mod)（128 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/go.mod)。
- [docs/swagger.yaml](evidence/docs/swagger.yaml)（560 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/docs/swagger.yaml)。
- [cmd/amass/main.go](evidence/cmd/amass/main.go)（184 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go)。
- [internal/enum/cli.go](evidence/internal/enum/cli.go)（517 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go)。
- [internal/subs/cli.go](evidence/internal/subs/cli.go)（378 行）：[固定提交原文](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
