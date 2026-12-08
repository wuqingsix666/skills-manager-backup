# Gitleaks 知识与判断规则

## 核心概念

- git 模式扫描提交patch，dir扫描工作区，二者覆盖不同。
- --config 优先于环境变量/仓库.gitleaks.toml，无配置才使用内置默认。
- 自定义配置可替换默认规则；extend/useDefault决定是否继承。
- baseline与allowlist影响可见结果，需报告其版本和排除原因。

## 决策规则

- 历史泄露排查使用 git，当前未提交文件使用 dir，按任务分别报告。
- 只需本地检测不调用密钥对应服务，也不将发现提交到第三方。
- 默认--redact并限制报告权限；引用规则与位置，省略secret值。

## 本地上游地图

- [README.md](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/README.md)
- [config/gitleaks.toml](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/config/gitleaks.toml)
- [.pre-commit-hooks.yaml](https://github.com/gitleaks/gitleaks/blob/b58d3f102cf3a2c84cb7f923d05c25c9b1aed84b/.pre-commit-hooks.yaml)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

