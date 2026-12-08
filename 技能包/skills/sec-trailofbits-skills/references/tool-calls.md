# Trail of Bits Skills：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

README.md:25-31 核验的 Codex marketplace 接口是 `codex plugin marketplace add trailofbits/skills`、`codex plugin list`、`codex plugin add <plugin-name>@trailofbits`；README.md:11-18 另有 Claude `/plugin marketplace add` 与 `/plugin menu`。这些是客户端安装/管理操作，本文只记录接口，不自动执行。
离线读取无需插件安装：
```sh
python scripts/read_upstream.py list --glob 'plugins/*/skills/*/SKILL.md' --limit 100
python scripts/read_upstream.py search 'CodeQL' --glob '*.md' --limit 25
python scripts/read_upstream.py read README.md --max-chars 24000
```
选中插件后先用 list 得到真实路径，再 read 其 SKILL.md。脚本运行方式及依赖由具体插件给出，不编造统一 `tob scan` 命令。`Makefile` 的 `make check` 是本库贡献质量检查（README.md:154-156），不是目标项目漏洞扫描。

## 原始知识与归档读取

完整固定提交源码位于 [项目归档索引](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 指定的已有 E 盘路径；技能内不复制 ZIP，可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out research/NEW_LAB/selected.txt` 只导出选定普通文件，限本项目 research 新建子目录，拒绝覆盖、越界和链接；先 list 确认路径。read/extract 单文件上限16 MiB，search 还有总量与文件数预算并报告截断；特殊归档成员不跟随。每次访问校验完整归档 SHA、大小及来源字段，不执行上游内容。
