---
name: sec-aircrack-ng
description: "审阅 Aircrack-ng 无线工具能力、捕获格式和离线证据，解释 WiFi 认证/加密前提；用于授权无线审计规划与已有流量分析。"
---

# Aircrack-ng

本技能适配 [aircrack-ng/aircrack-ng](https://github.com/aircrack-ng/aircrack-ng)，依据固定提交 `2f393aefda9c8f1b1f2486c14d43d5708fe625e9`（2026-10-09 快照）。

Aircrack-ng WiFi 审计工具套件适配，保留监测、网卡/驱动测试、注入/重放、WEP/WPA-PSK 审计及捕获处理源代码。入口以离线资料、能力辨识和审计计划为主。

## 工作流

1. 确认授权 SSID/BSSID、加密认证类型、样本来源、采集点与网卡/驱动能力，先处理已有捕获文件。
2. 区分 Beacon/认证交换/数据帧、握手材料和候选口令审计前提，不从“有 cap 文件”推断材料完整。
3. 把离线分析/解密与主动发射/注入/断开连接明确区分，选取完成评估所需的最小能力。
4. 输出协议/捕获质量、可验证的配置风险与口令策略建议，不声称工具能破解任意 WPA3 或强加密。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。空口主动发射可影响真实用户；本技能不自动去认证、注入或建假 AP。WPA-PSK 离线口令验证能力不等于绕过任何密码学；WPA3/Enterprise 不能套用 WPA2-PSK 假设。
