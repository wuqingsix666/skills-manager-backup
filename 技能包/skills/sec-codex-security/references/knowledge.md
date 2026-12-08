# Codex Security：核心知识与原始资料地图

- `README.md:6-17`：范围、并行发现、验证修复与导出总览。
- `plugins/codex-security/skills/`：security-scan、deep-security-scan、security-diff-scan、finding-discovery、validation、triage-finding、attack-path-analysis、threat-model、define-security-policy、fix-finding、verify-fix、assess-patch-risk、propose-security-hardening、track-findings、vulnerability-writeup。
- `sdk/typescript/docs/cli.md`：扫描模式、参数、成本、导出与 provider；`sdk/typescript/README.md`：SDK 生命周期与远程认证。
- `docs/project-configuration.md`：项目配置、policy 与可重复运行；配置不得覆盖当前用户任务边界。
- `github-action/README.md`、`action.yml`：CI scope、阈值和 artifact；失败、partial scan 与 finding 阈值应分别解读。
- `docker/README.md` 与 compose 文件：多仓/分阶段运行；不是现成虚拟机镜像。
- `sdk/typescript/docs/findings-service.md`：preview finding 服务、去重和认证限制。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
