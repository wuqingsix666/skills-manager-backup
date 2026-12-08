---
name: asa-web-api-practice
description: 为 Web/API 授权测试建立二账号、对象归属与接口权限的请求矩阵，在自建靶场复现 BOLA/IDOR 并验证修复。用于实战学习、已授权 API 测试设计和修复回归；本技能自带的演练只操作合成回环服务。
---

# Web/API 授权实战练习

先把接口、身份、对象归属和允许的动作写成矩阵，再用对照请求验证；不能用“登录成功”推断对象权限，也不能用一个 200 响应推断跨账号泄露。

- 从 [二账号测试与证据流程](references/method.md) 选择当前要验证的边界。
- 需要可运行练习时，使用 [本地 HTTP 靶场](references/local-lab.md)：同一合成接口的缺陷版与修复版，实际请求并记录响应。它不接受外部 URL。
- GitHub 来源、固定 commit、WSTG v4.2 与 crAPI 条件见 [来源](references/sources.md)。

实际对象测试使用用户已有的授权范围和可控测试账号/对象，只执行所需的有限请求。没有第二账号或对象归属证据时，保留确切缺条件；不把状态码差异、随机对象编号或扫描器候选直接写成确认问题。将已观察、推断和待验证项分开，修复后用原测试矩阵复测。

本次内置练习只证明合成服务中的对象归属校验，不能代表真实产品、crAPI、JWT、接口功能权限、并发或租户全链路已验收。需要复核结论时可读取同库 [独立安全验证](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-security-verification/SKILL.md)；二进制或 Electron 证据追踪可使用 [REA](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/sec-rea/SKILL.md)。
