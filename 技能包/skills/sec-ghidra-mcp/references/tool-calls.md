# GhidraMCP：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

已准备的源码环境可读帮助：`python bridge_mcp_ghidra.py --help`。脚本 :290-298 核验参数 `--ghidra-server`、`--mcp-host`、`--mcp-port`、`--transport`（stdio/sse）。README.md:82 的接入示例：
```sh
python bridge_mcp_ghidra.py --transport sse --mcp-host 127.0.0.1 --mcp-port 8081 --ghidra-server http://127.0.0.1:8080/
```
MCP 只读签名来自 bridge：`list_methods(offset=0, limit=100)` (:61)、`decompile_function(name)` (:75)、`decompile_function_by_address(address)` (:179)、`get_xrefs_to(address, offset=0, limit=100)` (:228)、`list_strings(offset=0, limit=2000, filter=None)` (:273)。先确认当前 program 再查询。
`rename_function`、`rename_data`、`set_function_prototype`、`set_local_variable_type`、comment 工具会写数据库。不能把模型建议当成无需记录的自动修正。
```sh
python scripts/read_upstream.py read bridge_mcp_ghidra.py --max-chars 30000
python scripts/read_upstream.py read README.md --max-chars 18000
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
