# IDA Pro MCP：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

已安装环境可用只读帮助/配置：`ida-pro-mcp --help`、`ida-pro-mcp --config`；入口见 pyproject.toml:42-44，配置选项见 README.md:44。
headless 接入的上游核验形式（README.md:192-204）：
```sh
uv run idalib-mcp --stdio
uv run idalib-mcp --host 127.0.0.1 --port 8745
```
这些会启动服务/worker；阅读归档无需运行。MCP 会话接口（README.md:247-251）：
```text
idb_list()
idb_open(input_path, mode="prefer_headless", run_auto_analysis=True, build_caches=True, init_hexrays=True, preferred_session_id="")
server_health(database=<returned-session-id>)
idb_close(database, save=True)
```
README.md:239 核验 `decompile("main", database="binary_a")` 形式；必须使用实际会话，不能照抄假 ID。mode 可为 prefer_headless/force_headless/prefer_gui/force_gui（:220-225）。
```sh
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py list --glob 'skills/idapython/docs/*' --limit 60
```
旧 GUI 安装会改 IDA/客户端配置；这里只保留接口，不自动执行卸载或迁移。

## 原始知识与归档读取

完整固定提交源码存于 `upstream/source-*.zip`，可直接展开检查；可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out NEW_OUTPUT_PATH` 只导出选定文件且拒绝覆盖；请先 list 确认真正存在的路径。read 的字符上限和 search 的 8MB 单文件上限意味着输出可被截断，大文件完整内容仍在归档中。
