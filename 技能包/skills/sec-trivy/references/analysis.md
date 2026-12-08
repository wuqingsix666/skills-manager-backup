# Trivy 独立分析

## 核心与架构

Trivy 以 target 与 scanner 两个维度组织安全检查：同一输入可提取包/SBOM、查已知漏洞、检查配置、secret 与许可证。选择错误 target/scanner 会造成误解覆盖或额外网络访问。

Go CLI 使用 Cobra，pkg/commands/app.go 注册 image/filesystem/rootfs/repo/server/config/sbom/VM/Kubernetes 等命令，artifact 分析器与数据库/规则服务协同；operator/actions/IDE 组件是独立仓。

## 输入输出

输入为镜像引用/归档、目录、远程仓库、SBOM、IaC、VM或集群；输出文本/JSON/SARIF/SBOM等。镜像 tag 可变，应使用 digest 或记录解析结果；扫描报告可能含路径和 secret 片段。

## 运行依赖与版本

需要 Trivy 发行、漏洞/Java数据库、检查规则与缓存；不同 target 还需 registry、容器环境或 Kubernetes 权限。数据库、镜像、operator 与 release资产不包含在源码快照中自动就绪。

## 适用性与限制

已知漏洞扫描受数据库时效、包识别和厂商回补影响；未发现不证明无漏洞。misconfiguration 不等同运行态全部风险，secret匹配不证明密钥有效。云凭据与私有镜像内容需保持任务范围。

## 原始证据

固定提交：`3f664e55b7b3f636f29d82f38340fd899c96fedc`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/aquasecurity/trivy/blob/3f664e55b7b3f636f29d82f38340fd899c96fedc/README.md)
- [pkg/commands/app.go](https://github.com/aquasecurity/trivy/blob/3f664e55b7b3f636f29d82f38340fd899c96fedc/pkg/commands/app.go)

