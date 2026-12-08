# 上游离线知识库索引

来源：https://github.com/bee-san/Ciphey；固定提交：`0e135fc2cff506747c78d77994ec1a6c2a864dbb`。

完整源码档案：[source-0e135fc2cff5.zip](../upstream/source-0e135fc2cff5.zip)；共 296 个文件。
已展开 62 个文档、技能、许可证或调用接口文件，均保留原始内容。

全部路径及映射见 [readable-files.json](../upstream/readable-files.json)，完整仓库文件列表见 [file-inventory.json](../upstream/file-inventory.json)。

## 快速入口

- [README.md](../references/upstream/README.md)
- [.github/ISSUE_TEMPLATE/bug_report.md](../references/upstream/.github/ISSUE_TEMPLATE/bug_report.md)
- [.github/ISSUE_TEMPLATE/feature_request.md](../references/upstream/.github/ISSUE_TEMPLATE/feature_request.md)
- [.github/ISSUE_TEMPLATE/proposal--large-feature--large-idea-.md](../references/upstream/.github/ISSUE_TEMPLATE/proposal--large-feature--large-idea-.md)
- [.github/ISSUE_TEMPLATE/technical-debt.md](../references/upstream/.github/ISSUE_TEMPLATE/technical-debt.md)
- [Cargo.toml](../references/upstream/Cargo.toml)
- [Dockerfile](../references/upstream/Dockerfile)
- [LICENSE](../references/upstream/LICENSE)
- [SECURITY.md](../references/upstream/SECURITY.md)
- [benches/README.md](../references/upstream/benches/README.md)
- [docs/README.md](../references/upstream/docs/README.md)
- [docs/ares_architecture.md](../references/upstream/docs/ares_architecture.md)
- [docs/ares_overview.md](../references/upstream/docs/ares_overview.md)
- [docs/astar.md](../references/upstream/docs/astar.md)
- [docs/astar_algorithm_improvements.md](../references/upstream/docs/astar_algorithm_improvements.md)
- [docs/astar_decoder_specific_nodes.md](../references/upstream/docs/astar_decoder_specific_nodes.md)
- [docs/astar_human_checker_improvements.md](../references/upstream/docs/astar_human_checker_improvements.md)
- [docs/astar_node_with_decoder_implementation_plan.md](../references/upstream/docs/astar_node_with_decoder_implementation_plan.md)
- [docs/benchmarks.md](../references/upstream/docs/benchmarks.md)
- [docs/changes/2024-03-11-fix-duplicate-human-prompts.md](../references/upstream/docs/changes/2024-03-11-fix-duplicate-human-prompts.md)
- [docs/changes/2024-03-21-add-vigenere-decoder.md](../references/upstream/docs/changes/2024-03-21-add-vigenere-decoder.md)
- [docs/changes/2024-07-01-wordlist-checker.md](../references/upstream/docs/changes/2024-07-01-wordlist-checker.md)
- [docs/changes/2024-07-02-sensitivity-trait.md](../references/upstream/docs/changes/2024-07-02-sensitivity-trait.md)
- [docs/changes/2024-07-10-astar-refactor.md](../references/upstream/docs/changes/2024-07-10-astar-refactor.md)
- [docs/changes/2024-07-10-astar-simplified-heuristic-rewrite.md](../references/upstream/docs/changes/2024-07-10-astar-simplified-heuristic-rewrite.md)
- [docs/changes/2024-07-10-astar-simplified-heuristic.md](../references/upstream/docs/changes/2024-07-10-astar-simplified-heuristic.md)
- [docs/changes/2024-07-10-improve-string-pruning.md](../references/upstream/docs/changes/2024-07-10-improve-string-pruning.md)
- [docs/changes/2024-07-10-remove-cipher-mapping.md](../references/upstream/docs/changes/2024-07-10-remove-cipher-mapping.md)
- [docs/changes/2024-07-10-remove-decoder-popularity.md](../references/upstream/docs/changes/2024-07-10-remove-decoder-popularity.md)
- [docs/changes/2024-07-10-wait-athena-checker.md](../references/upstream/docs/changes/2024-07-10-wait-athena-checker.md)
- [docs/changes/wordlist.md](../references/upstream/docs/changes/wordlist.md)
- [docs/config_file_implementation_plan.md](../references/upstream/docs/config_file_implementation_plan.md)
- [docs/database_implementation.md](../references/upstream/docs/database_implementation.md)
- [docs/enhanced_detection_plan.md](../references/upstream/docs/enhanced_detection_plan.md)
- [docs/first_run_implementation_plan.md](../references/upstream/docs/first_run_implementation_plan.md)
- [docs/hash_crack_decoder_plan.md](../references/upstream/docs/hash_crack_decoder_plan.md)
- [docs/incident_response.md](../references/upstream/docs/incident_response.md)
- [docs/invisible_characters.md](../references/upstream/docs/invisible_characters.md)
- [docs/package-managers.md](../references/upstream/docs/package-managers.md)
- [docs/parallel_astar_implementation.md](../references/upstream/docs/parallel_astar_implementation.md)
- [docs/parallel_astar_implementation_clarifications.md](../references/upstream/docs/parallel_astar_implementation_clarifications.md)
- [docs/parallel_astar_search.md](../references/upstream/docs/parallel_astar_search.md)
- [docs/parallelization.md](../references/upstream/docs/parallelization.md)
- [docs/plaintext_identification.md](../references/upstream/docs/plaintext_identification.md)
- [docs/sensitivity.md](../references/upstream/docs/sensitivity.md)
- [docs/storage.md](../references/upstream/docs/storage.md)
- [docs/threat_model.md](../references/upstream/docs/threat_model.md)
- [docs/using_ares.md](../references/upstream/docs/using_ares.md)
- [docs/wait_athena.md](../references/upstream/docs/wait_athena.md)
- [docs/wordlist.md](../references/upstream/docs/wordlist.md)
- [images/README.md](../references/upstream/images/README.md)
- [security/SECURITY.md](../references/upstream/security/SECURITY.md)
- [security/incident_response.md](../references/upstream/security/incident_response.md)
- [security/threat_model.md](../references/upstream/security/threat_model.md)
- [src/cli_input_parser/README.md](../references/upstream/src/cli_input_parser/README.md)
- [src/cli_pretty_printing/README.md](../references/upstream/src/cli_pretty_printing/README.md)
- [src/config/readme.md](../references/upstream/src/config/readme.md)
- [src/decoders/README.md](../references/upstream/src/decoders/README.md)
- [src/filtration_system/README.md](../references/upstream/src/filtration_system/README.md)
- [src/searchers/README.md](../references/upstream/src/searchers/README.md)
- [src/storage/README.md](../references/upstream/src/storage/README.md)
- [tests/test_fixtures/README.md](../references/upstream/tests/test_fixtures/README.md)

## 完整性与边界

源码 ZIP 是本项目完整仓库快照；未展开的源码、字典、规则、测试样本仍在其中。外部网站、子模块、Git LFS 实体与发行版二进制不等同于本仓库快照，入口及指针已原样保留。此包未安装或执行上游工具。
