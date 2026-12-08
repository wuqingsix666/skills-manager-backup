# MobSF：项目分析

## 定位与能力范围

Android、iOS 与 Windows Mobile 安全研究平台的适配，覆盖包/源码静态分析、设备动态分析、Frida/网络证据和报告接口。首选用户已有报告或可信本地样本。

## 架构与核心流程

Python/Django Web/API 核心调度 StaticAnalyzer 与 DynamicAnalyzer；API 路由由 mobsf/MobSF/urls.py 注册。静态按文件类型分派，动态依赖设备/模拟器、ADB/Frida 或 iOS 服务。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | APK/IPA/源码 ZIP 等支持样本、已有 JSON/PDF、动态日志、样本 hash 与版本信息、API 集成需求。 |
| 输出 | 移动风险证据表、静态/动态结论区分、版本差异、规则误报/suppression 审阅、REST 参数映射。 |

## 依赖与适配

本快照 Python >=3.12 与 pyproject 依赖；反编译工具、分析规则和设备/模拟器是额外运行依赖。mobsfscan 是独立项目。

## 适用与限制

静态规则命中不证明代码路径可达。IPA 加密、混淆、原生库和动态下载会限制覆盖；动态分析会运行样本。样本 hash 是 API 索引，不是漏洞结论。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（121 行）：[固定提交原文](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/README.md)。
- [pyproject.toml](evidence/pyproject.toml)（68 行）：[固定提交原文](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/pyproject.toml)。
- [mobsf/MobSF/urls.py](evidence/mobsf/MobSF/urls.py)（482 行）：[固定提交原文](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py)。
- [mobsf/MobSF/views/api/api_static_analysis.py](evidence/mobsf/MobSF/views/api/api_static_analysis.py)（339 行）：[固定提交原文](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
