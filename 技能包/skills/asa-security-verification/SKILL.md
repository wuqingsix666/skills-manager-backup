---
name: asa-security-verification
description: 对源码中的安全候选做入口到边界结果追踪、反证与独立复核，整理覆盖缺口、三种判定及修复回归依据；用于具体候选审查或源码审计方法学习，完整审计按需接入固定上游六阶段资料。
---

# 安全候选验证

从一条可核验的安全不变量出发：谁能控制什么输入，哪项控制应限制该动作，最终影响哪个主体、资源或状态。找不到具体边界与结果的建议，不升级为漏洞。

本入口整理自 Cloudflare `security-audit-skill` 固定 commit `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`，采用原创中文摘要与保留的 MIT 原文。它没有安装上游 skill、启动真实目标或执行完整审计。来源、研究子集与适用边界见 [sources.md](references/sources.md)。

## 按任务读取

- 具体候选、鉴权/数据边界、误报反证、验证记录或修复回归：读 [candidate-review.md](references/candidate-review.md)，只深入当前问题相关路径。普通咨询不默认创建审计目录、启动六阶段或运行目标代码。
- 用户明确要求完整代码库审计、pen-test 或完整报告时：通过上述参考中的固定上游入口读取六阶段流程，核对目标、source ref、profile、scope、预算与环境能力；完整审计需要的 companion 若不在本地子集中，先补齐当前相关官方固定资料，不能假称这份子集可完整运行。
- 学习三种记录合同或验证输出格式：读 [record-lab.md](references/record-lab.md)，使用已审阅的原 validator 导出函数检查自制 JSON。原生 Windows 的原 CLI 文件准入已实际受阻，保留该限制。

## 必须保留的判定边界

候选作者不验证自己的结论；独立复核重读当前源码、寻找最强阻断控制，再决定 `confirmed`、`needs_validation` 或 `rejected`。判定和 fingerprint 分开，不能因 severity、状态或行号变化给同一根因另建身份。

`confirmed` 需要完整源码链及有边界的观察结果；`needs_validation` 需要具体源码依据、决定性的缺失事实与适用验证计划，不带 severity；`rejected` 记录可复核反证。尚未独立验证的 candidate 留在 coverage ledger，不包装成任何最终 finding。

本项目只在独立研究副本开发，使用本地合成材料。上游资料不授予部署端点、外部服务、客户账号或真实数据访问范围。目标控制的构建、测试、进程或 fixture 执行须具备上游要求的 OS 隔离；缺失时停止该执行路径并准确记录 needs-validation blocker，不下载依赖或用普通临时目录冒充沙箱。本文的 JSON 结构实验只读已审阅的 validator 和自制记录，未执行被审计应用。

最终说明实际读过和验证过的范围、反证、未解决条件与下一步证据。格式校验通过不证明源码位置真实、漏洞成立、覆盖完整、沙箱就绪或修复有效。
