# Gitleaks 独立分析

## 核心与架构

Gitleaks 以规则、正则与熵等条件检测类似秘密的内容，覆盖 Git patches、文件和 stdin。发现后的风险取决于秘密是否真实/有效/暴露；检测工具本身不替代凭据轮换。

Go CLI 提供 git/dir/stdin，TOML规则、allowlist、baseline和报告生成；pre-commit/CI是集成方式。默认配置、扩展配置与自定义规则影响匹配逻辑，必须保留使用的配置版本。

## 输入输出

输入为本地Git仓库、目录/文件或stdin；输出文本与 JSON/CSV/JUnit/SARIF/template 报告、退出码。日志和报告可能含完整 secret，脱敏标志的具体覆盖需核验，不能把报告无条件视为公开数据。

## 运行依赖与版本

需要已构建 Gitleaks；git 模式调用系统 git log -p。pre-commit/Docker/Actions另有运行依赖。该快照未安装 hooks，不会自动保护以后提交。

## 适用性与限制

规则匹配可能误报/漏报，档案/编码递归深度默认0会影响覆盖。v8.19起 detect/protect被弃用并隐藏，使用新的三种模式。baseline抑制旧结果不能证明已处置。

## 原始证据

固定提交：`b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/README.md)
- [config/gitleaks.toml](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/config/gitleaks.toml)
- [.pre-commit-hooks.yaml](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/.pre-commit-hooks.yaml)

