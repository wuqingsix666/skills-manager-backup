# Awesome Hacking：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

没有核验到本仓库提供渗透 CLI/API/MCP；其真实接口是 Markdown 目录的读、搜、跳转。不得编造 `awesome-hacking scan`。
```sh
python scripts/read_upstream.py read README.md --max-chars 24000
python scripts/read_upstream.py search 'reverse' --glob '*.md' --limit 20
python scripts/read_upstream.py search 'cryptography' --glob '*.md' --limit 20
python scripts/read_upstream.py list --glob '*' --limit 50
```
来源：README.md 的 Awesome Repositories、Other Useful Repositories 标题。若离线目录只含外部 URL，则报告“外链待核验”，不声称已下载工具。无需运行链接中任何命令即可完成项目发现。

## 原始知识与归档读取

完整固定提交源码存于 `upstream/source-*.zip`，可直接展开检查；可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out NEW_OUTPUT_PATH` 只导出选定文件且拒绝覆盖；请先 list 确认真正存在的路径。read 的字符上限和 search 的 8MB 单文件上限意味着输出可被截断，大文件完整内容仍在归档中。
