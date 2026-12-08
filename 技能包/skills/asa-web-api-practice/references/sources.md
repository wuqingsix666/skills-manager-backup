# 固定来源与许可

资料读取日期：2026-10-13。以下为官方 GitHub 来源的有限选取，原文件、Git blob SHA 与 SHA256 在各 source-manifest 中，不代表全仓库、完整工具链或真实部署已导入。

| 来源 | 固定版本与用途 | 许可材料 |
| --- | --- | --- |
| [yaklang/hack-skills](https://github.com/yaklang/hack-skills/tree/6fbf0bc8d5c71830d62543a308d8744606c43d7c) | API 授权、IDOR、认证分类和证据模板；本次 head 与旧知识归档 commit 相同，是复核而非上游升级。 | MIT；本地 [原许可](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/yaklang--hack-skills/upstream/LICENSE) |
| [OWASP WSTG v4.2](https://github.com/OWASP/wstg/tree/dd33419e10edb22b78d89325a6c2aad9f184e3a2) | `WSTG-v42-ATHZ-02/03/04`：授权绕过、权限提升、IDOR。固定稳定标签 v4.2，不混入 master v5.0 开发草案。 | OWASP/原作者，CC-BY-SA-4.0；[原许可](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/OWASP--wstg/upstream/LICENSE)。本技能 method 适配文档注明来源与修改并遵循同许可；原创靶场代码与 OWASP 软件不是同一产物。 |
| [OWASP/crAPI](https://github.com/OWASP/crAPI/tree/b5fc307f3e5f875809b095b771108ef342a33724) | 官方 API 训练挑战，发展分支 develop 的固定研究快照；本轮没有下载镜像或运行环境。 | Apache-2.0；[原许可](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/OWASP--crAPI/upstream/LICENSE.md) |
| [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8) | 候选、反证、独立复核与结构化记录。详见同库 [独立验证入口](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-security-verification/SKILL.md)。 | MIT；[原许可](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/upstream/LICENSE) |

可读快照：

- [HackSkills 资料摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/yaklang--hack-skills/source-manifest.json)
- [WSTG 资料摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/OWASP--wstg/source-manifest.json)
- [crAPI 资料摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/OWASP--crAPI/source-manifest.json)
- [Cloudflare 资料摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/source-manifest.json)

本技能没有注册真实工具或运行上游安装命令，未声明这些来源的全部深层链接和依赖均已离线可用。当前实际运行证据应查看本项目 QA，不能以来源文档中的案例成绩替代本轮验证。
