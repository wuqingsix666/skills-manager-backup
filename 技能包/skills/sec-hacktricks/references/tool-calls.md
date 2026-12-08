# HackTricks：核验接口与调用边界

上游程序示例是历史接口记录，未在本项目安装或执行。当前离线入口为项目级只读归档工具；旧技能根的 `scripts/read_upstream.py` 尚未适配本项目布局。上游工具运行依当前任务授权与依赖环境。

从本项目根目录进行导航、检索和 Markdown 阅读；详细文章路径先 list 确认：
```sh
python -B scripts/read_knowledge_archive.py --skill sec-hacktricks read src/SUMMARY.md --max-chars 4000
python -B scripts/read_knowledge_archive.py --skill sec-hacktricks search 'Reverse' --glob 'src/SUMMARY.md' --limit 10
python -B scripts/read_knowledge_archive.py --skill sec-hacktricks list --glob 'src/*.md' --limit 10
```
选择 SUMMARY 中精确路径，再用 read 阅读文章；它们的命令是第三方工具示例，需确认工具版本/环境后才可实际使用。没有核验到 `hacktricks scan` 或统一 MCP endpoint。
README.md:38-44 核验 `docker compose up` 可构建/启动本地站点；这会拉镜像并启动服务，离线阅读本包不需执行。README.md:33 的替代 Docker 命令含 git checkout/pull，会改变快照，不作为固定证据检索接口。

## 原始知识与归档读取

完整 ZIP 位于 [项目归档目录](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 指定的已有 E 盘路径。先读 [固定归档导航](upstream-index.md) 与 [本轮引用记录](../upstream/lab-archive-reference.json)；[原始来源记录](../upstream/provenance.json) 保留历史展开失败状态。ZIP 中 README.md 是符号链接，不能按普通文件读取；本轮从普通成员 `src/SUMMARY.md` 导航。

每次读取校验完整 SHA256、大小及来源字段。符号链接和特殊成员会跳过，不跟随、不提取；read/extract 单文件上限 16 MiB，search 总量与文件数有限制并报告截断。导出仅允许本项目 `research/` 下新建子目录中的单文件，拒绝既存目标和父目录。资料中的 Docker、扫描和部署命令没有在本轮执行；外链、子模块和发行二进制未自动镜像。
