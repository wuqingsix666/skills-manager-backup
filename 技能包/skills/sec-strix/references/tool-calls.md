# Strix：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

pyproject.toml:57-58 核验 `strix = strix.interface.main:main`。已装工具先读 `strix --help`。README.md:205-211 核验 `strix --target <local-path-or-URL>`；:222-223 支持合约 + base URL；:237 支持 `--target-list`；:244-247 非交互为 `-n/--non-interactive`。
本地已生成结果查看（README.md:183-190）：
```sh
strix view
strix view my-run-name
```
查看会启动本地服务；无需暴露 0.0.0.0。README.md:276 核验 CI 示例 `strix -n -t ./ --scan-mode quick`。模型配置键为 `STRIX_LLM`、`LLM_API_KEY`，可选 `LLM_API_BASE`；值按 provider 配置，不保存密钥。
`strix cloud` 管理云接口，README 记录 login、scans、vulns 等命令；cloud 上传不是本地查看。`~/.strix/mcp-servers.json` 列出服务器，条目含 name/transport/url/auth/allowed_tools（README 的 MCP 段），不能把 token 写入技能。
```sh
python scripts/read_upstream.py read pyproject.toml --max-chars 9000
python scripts/read_upstream.py list --glob '*/SKILL.md' --limit 25
python scripts/read_upstream.py search 'allowed_tools' --glob '*.md' --limit 10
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
