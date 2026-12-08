# Sliver：项目分析

## 定位与能力范围

Sliver adversary emulation 框架的规划与结果分析适配。完整上游保留 server/client/implant、传输、构建、扩展和任务接口；本技能不自动生成/部署 implant 或建立 C2。

## 架构与核心流程

Go server 与 operator client 通过 RPC 协作，server 管理会话、beacon、jobs、事件与任务；implant 有独立执行/传输层。protobuf/rpcpb/services.proto 是真实服务方法及消息类型的契约。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 既有 server/client 配置、演练计划、RPC schema、脱敏 session/beacon/task/event 日志与防守告警。 |
| 输出 | 架构与接口能力图、任务/事件时间线、检测覆盖、配置依赖与演练修复建议。 |

## 依赖与适配

Go 构建与协议定义/生成工具；服务端、客户端、implant 和扩展的版本/证书配置需匹配。源码内依赖与外部扩展分别核对。

## 适用与限制

只保存源码与协议不表示已经运行环境。session 在线交互和 beacon 异步任务不能互换；C2、载荷、隐蔽/驻留和凭据能力不自动执行。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（33 行）：[固定提交原文](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/README.md)。
- [client/command/help/help.go](evidence/client/command/help/help.go)（128 行）：[固定提交原文](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/client/command/help/help.go)。
- [protobuf/rpcpb/services.proto](evidence/protobuf/rpcpb/services.proto)（320 行）：[固定提交原文](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
