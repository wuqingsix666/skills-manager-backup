# Shannon：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

README.md:146-152 核验 npm CLI 包 `@keygraph/shannon` 的 setup 与 start：
```text
npx @keygraph/shannon@latest setup
npx @keygraph/shannon@latest start -u https://your-test-app.example -r /path/to/your/repo
```
这是上游接口示意；`@latest` 会拉取不固定版本，归档任务应从 provenance 的固定 SHA 源码构建或用已核验匹配版本，不把上述示意当成可复现锁定安装。setup 写身份配置，start 会启动 Docker 与主动验证。
已安装匹配 CLI 时先查其帮助；准确额外参数通过 `docs/ai-providers.md`、配置与源码确认。README.md:393-397 核验自定义模型文件参数 `--models-config`。不伪造通用 `shannon scan`、MCP 工具名或 API endpoint。
读取已有知识与接口：
```sh
python scripts/read_upstream.py read docs/platforms.md --max-chars 22000
python scripts/read_upstream.py read docs/ai-providers.md --max-chars 26000
python scripts/read_upstream.py read docs/coverage-roadmap.md --max-chars 18000
```
报告消费端可读取 SARIF 2.1.0 与 JSON；CI 严重度阈值只对按项目规则已验证 findings 解释，不将 partial/失败结果当 clean pass。

## 原始知识与归档读取

完整固定提交源码存于 `upstream/source-*.zip`，可直接展开检查；可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out NEW_OUTPUT_PATH` 只导出选定文件且拒绝覆盖；请先 list 确认真正存在的路径。read 的字符上限和 search 的 8MB 单文件上限意味着输出可被截断，大文件完整内容仍在归档中。
