# HexStrike AI：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

已有环境的帮助入口：
```sh
python hexstrike_mcp.py --help
python hexstrike_server.py --help
```
客户端参数由 `hexstrike_mcp.py:5416-5423` 验证：`--server`、`--timeout`、`--debug`。README 核验接入形式为 `python hexstrike_mcp.py --server http://localhost:8888`；这会接 MCP 服务，不是安装底层工具。
已运行的本机后端只读检查：`GET http://127.0.0.1:8888/health`（hexstrike_server.py:9023）。MCP `server_health()`（hexstrike_mcp.py:3790）返回健康字典；`list_active_processes()`（:3854）列进程。不得凭名称猜测其它 MCP 参数。
客户端 JSON 常见键为 `mcpServers`、`command`、`args`；参考 `hexstrike-ai-mcp.json`。服务 API 的 POST route 可能启动主动工具或修改文件，先核对 route body。
```sh
python scripts/read_upstream.py read hexstrike-ai-mcp.json --max-chars 12000
python scripts/read_upstream.py search 'def checksec_analyze' --glob 'hexstrike_mcp.py' --limit 5
python scripts/read_upstream.py search '@app.route' --glob 'hexstrike_server.py' --limit 25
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
