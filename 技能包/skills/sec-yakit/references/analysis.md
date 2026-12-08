# Yakit：项目分析

## 定位与能力范围

Yakit 交互式安全平台的 GUI/协议适配。保留 MITM、HTTP History、Web Fuzzer、插件/Yak 脚本、反连等能力的来源入口；本技能重点是流量、配置、脚本与接口审阅。

## 架构与核心流程

Yakit 是 Electron/前端客户端，通过 Yak 引擎的 gRPC 服务操作安全能力。app/protos/grpc.proto 定义服务、请求/响应和流式调用；Yaklang 引擎实现在独立仓库，不由 Yakit 源码 ZIP 自动提供。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | Yakit/Yak 版本、HTTP History/任务结果、插件脚本、grpc.proto、MITM/Fuzzer 配置与范围。 |
| 输出 | GUI-协议映射、流量/任务证据、脚本风险与配置解释、客户端/引擎兼容性分析。 |

## 依赖与适配

Electron/Node/前端工程与独立 Yak gRPC 引擎；客户端源码内的 proto 不等于正在运行的引擎已实现相同版本。

## 适用与限制

README 的“百分百替代”属于项目主张，不当作已验证结论。MITM 会改变信任与网络路径；热加载/插件会执行代码。反连、远程控制等完整代码能力保留在上游，但不在入口自动部署。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（172 行）：[固定提交原文](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/README.md)。
- [cli/package.json](evidence/cli/package.json)（11 行）：[固定提交原文](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/cli/package.json)。
- [app/protos/grpc.proto](evidence/app/protos/grpc.proto)（10431 行）：[固定提交原文](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
