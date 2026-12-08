# Aircrack-ng：项目分析

## 定位与能力范围

Aircrack-ng WiFi 审计工具套件适配，保留监测、网卡/驱动测试、注入/重放、WEP/WPA-PSK 审计及捕获处理源代码。入口以离线资料、能力辨识和审计计划为主。

## 架构与核心流程

C 工具套件结合无线驱动/捕获能力和密码学库；airodump-ng、aircrack-ng、airdecap-ng、airmon-ng 等各自负责不同阶段。平台支持不等于每个平台的无线注入/monitor 功能相同。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 用户已有 CAP/PCAP、SSID/BSSID 与网络配置、捕获元信息、网卡/驱动资料及授权范围。 |
| 输出 | 无线认证/加密与采集质量分析、工具能力/硬件依赖矩阵、离线审计前提与防守建议。 |

## 依赖与适配

C/C++ 构建工具、OpenSSL/libgcrypt；monitor/injection 依赖平台、网卡和驱动。部分工具另需 libpcap、libnl、SQLite、ethtool 等。

## 适用与限制

空口主动发射可影响真实用户；本技能不自动去认证、注入或建假 AP。WPA-PSK 离线口令验证能力不等于绕过任何密码学；WPA3/Enterprise 不能套用 WPA2-PSK 假设。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（515 行）：[固定提交原文](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/README.md)。
- [manpages/aircrack-ng.1.in](evidence/manpages/aircrack-ng.1.in)（211 行）：[固定提交原文](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in)。
- [manpages/airdecap-ng.1.in](evidence/manpages/airdecap-ng.1.in)（89 行）：[固定提交原文](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
