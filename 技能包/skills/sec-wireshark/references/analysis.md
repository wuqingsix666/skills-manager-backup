# Wireshark：项目分析

## 定位与能力范围

Wireshark 协议解析与离线取证适配，保留 GUI、TShark、dumpcap、capinfos、editcap、mergecap、text2pcap 的接口入口。优先处理已有 PCAP/PCAPNG。

## 架构与核心流程

捕获层与解析层分离：dumpcap 负责采集，epan dissectors 解释协议，Wireshark/TShark 展示或导出字段；wiretap 负责多种捕获文件读写。GitHub 是官方 GitLab 的只读镜像。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 用户提供 PCAP/PCAPNG、必要的合法解密材料、过滤条件、采集位置和问题时间窗。 |
| 输出 | 包编号可追溯的协议证据、会话时间线、字段 CSV/JSON、过滤表达式及覆盖/采集限制。 |

## 依赖与适配

平台发行版与协议解析库；实时采集另需捕获驱动与权限。已有 PCAP 离线分析通常无需提升权限或启动 capture。

## 适用与限制

TLS 密文不因读取 PCAP 自动变成明文。checksum 错误、重传、乱序可能由采集点/网卡卸载引起；缺少包不能直接推断攻击。不要自动加载不可信 Lua 插件或导出的可执行内容。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（259 行）：[固定提交原文](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。

- 补充核对 [doc/man_pages/tshark.adoc](evidence/doc/man_pages/tshark.adoc)（2603 行）：[固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/tshark.adoc)。

- 补充核对 [doc/man_pages/capinfos.adoc](evidence/doc/man_pages/capinfos.adoc)（388 行）：[固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/capinfos.adoc)。
