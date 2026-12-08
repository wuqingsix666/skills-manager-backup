# HACK.SKILLS：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

本项目的主要接口是文件级技能读取，并非 `hack` 可执行程序。`README.md:71-79` 提到 `npx skills add yaklang/hack-skills`，这是外部技能分发器的安装接口；本包已保存文本，不需要为阅读重复安装。
只读定位示例：
```sh
python scripts/read_upstream.py read skills/hack/SKILL.md --max-chars 18000
python scripts/read_upstream.py list --glob 'skills/*/SKILL.md' --limit 150
python scripts/read_upstream.py search 'Volatility' --glob '*.md' --limit 20
```
识别主题后可读取 `skills/rsa-attack-techniques/SKILL.md` 或 `skills/vm-and-bytecode-reverse/SKILL.md`。这是定位文档，不是执行对应攻击。主题内出现的第三方命令须回到其工具版本与接口确认；本库不统一提供扫描参数、API 服务或凭据存储。

## 原始知识与归档读取

完整固定提交源码位于 [项目归档索引](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 指定的已有 E 盘路径；技能内不复制 ZIP，可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out research/NEW_LAB/selected.txt` 只导出选定普通文件，限本项目 research 新建子目录，拒绝覆盖、越界和链接；先 list 确认路径。read/extract 单文件上限16 MiB，search 还有总量与文件数预算并报告截断；特殊归档成员不跟随。每次访问校验完整归档 SHA、大小及来源字段，不执行上游内容。
