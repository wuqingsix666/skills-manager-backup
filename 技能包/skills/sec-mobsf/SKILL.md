---
name: sec-mobsf
description: "分析 MobSF 移动应用静态/动态报告和 REST 参数，归并 Android/iOS 风险证据；用于样本审阅、版本对比和自动化报告集成。"
---

# MobSF

本技能适配 [MobSF/Mobile-Security-Framework-MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF)，依据固定提交 `7a4785fb3b55949231dd2b5d7df82ccba02a114f`（2026-10-09 快照）。

Android、iOS 与 Windows Mobile 安全研究平台的适配，覆盖包/源码静态分析、设备动态分析、Frida/网络证据和报告接口。首选用户已有报告或可信本地样本。

## 工作流

1. 记录样本哈希、包版本、平台、来源和授权，先区分静态扫描资料与动态运行证据。
2. 按 manifest/权限、代码、资源、签名、网络配置、原生库等维度复核报告，将规则命中定位到文件/代码。
3. 需要动态验证时先说明设备/环境依赖、权限和可能的数据外发；不自动安装样本到真实设备或公开在线服务。
4. 对两个样本/报告比较新增风险和代码变化，保留 suppression 规则及误报理由，输出可追溯修复建议。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。静态规则命中不证明代码路径可达。IPA 加密、混淆、原生库和动态下载会限制覆盖；动态分析会运行样本。样本 hash 是 API 索引，不是漏洞结论。
