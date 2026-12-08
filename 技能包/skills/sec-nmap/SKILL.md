---
name: sec-nmap
description: "解释 Nmap 主机/端口/服务结果和 XML，审阅 NSE 脚本及范围、时序配置；用于网络资产盘点与授权安全评估规划。"
---

# Nmap

本技能适配 [nmap/nmap](https://github.com/nmap/nmap)，依据固定提交 `6b9d95c5f12efd9d53491b82a27423e0899b212b`（2026-10-09 快照）。

网络发现、端口状态、服务/系统识别与 Lua NSE 生态的适配；同时保留 Ncat、Nping、Zenmap 相关源码入口。默认从已有结果和脚本源码建立判断。

## 工作流

1. 确认目标、地址族、扫描时间和采集方式，先读取已有 XML/文本，不把未扫描端口计入安全结论。
2. 分别解释 host discovery、port state、service detection 与 OS guess；核对权限和探测类型对结果的影响。
3. 对所选 NSE 脚本读 categories、portrule/hostrule、action、参数及网络/写入行为，不能仅凭 safe 类别放行。
4. 生成资产与暴露面表，保留端口协议、状态 reason、服务证据、时间及未覆盖项。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。filtered、open|filtered 和 unreachable 不能合并成 closed；OS/service 指纹是推断。镜像 Star 不是全部用户量；源码包不等于平台安装程序。Nmap 使用定制许可，不能简单当 GPL。
