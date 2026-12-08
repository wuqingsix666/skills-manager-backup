# Codex Security：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

README.md:27-35 核验 npm 包名 `@openai/codex-security`，命令 `cs` 与 `codex-security` 为别名；以下只读帮助仅对已安装工具使用：
```sh
cs --help
cs scan --help
```
源码任务的已核验调用形式（README.md:79-88）：`cs scan . --path src --path tests`、`cs scan . --diff origin/main`、`cs scan . --mode deep`。运行会调用模型并产生成本/结果文件，应依据当前任务范围使用。
`cs policy .` 生成策略草稿（README.md:39-47）；`cs export --scan SCAN_ID --artifact threat-model --output threatmodel.md` 导出已有结果（:132-138）。`cs serve` 启动预览服务（:203-212），不是无影响的帮助命令。
TypeScript SDK 的真实入口（README.md:102-110）为 `new CodexSecurity()`、`await security.run('/path/to/repository')`，结束时 `await security.close()`；返回的 `reportPath` 指向报告。密钥变量按 README 的 `OPENAI_API_KEY`/`CODEX_API_KEY` 及 provider 文档核验，不写入报告或技能。
```sh
python scripts/read_upstream.py read sdk/typescript/docs/cli.md --max-chars 30000
python scripts/read_upstream.py list --glob 'plugins/codex-security/skills/*/SKILL.md' --limit 30
```

## 原始知识与归档读取

完整固定提交源码存于 `upstream/source-*.zip`，可直接展开检查；可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out NEW_OUTPUT_PATH` 只导出选定文件且拒绝覆盖；请先 list 确认真正存在的路径。read 的字符上限和 search 的 8MB 单文件上限意味着输出可被截断，大文件完整内容仍在归档中。
