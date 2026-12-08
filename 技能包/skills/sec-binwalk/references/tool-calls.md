# Binwalk 原始工具调用

本文件针对固定提交 `26713972e3f9f52dc37d4a421c4554b0bd9e82ef`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
binwalk --help
binwalk --version
binwalk --list
binwalk E:/samples/firmware.bin
binwalk --log - E:/samples/firmware.bin
```
最后一项将 JSON 结果写 stdout；不附加提取参数。熵分析为 `--entropy`；输出图或日志文件会写入指定位置。

## v3 参数
`-L/--list`、`--stdin`、`-e/--extract`、`--carve`、`-M/--matryoshka`、`-a/--search-all`、`-E/--entropy`、`--png`、`--log`、`--threads`、`-x/--exclude`、`-y/--include`、`--directory`。
`--directory` 默认 extractions；include 与 exclude 冲突，entropy 与 extract 冲突。短参数未明确时使用长参数，避免同名短字母猜测。

## 证据
README.md:1–15 明确 Rust v3、识别/提取与库接口；29–34 原始示例/帮助。
src/cliparser.rs:1–70 为完整 clap 参数定义；src/main.rs:12–21 显示模块边界。旧 `binwalk` Python import 不是此版本的原生库调用。

## 原始接口保全

本项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 引用原 E 盘固定源码归档，本技能 upstream 目录只保存来源与清单。需要原始参数时从 [upstream-index.md](upstream-index.md) 和本技能 [read_upstream.py](../scripts/read_upstream.py) 定位；入口调用共享 reader 并核对完整摘要及来源。源码单成员提取只允许项目 research/ 全新子目录、上限 16 MiB；这与上文实际工具的提取/运行参数不同，具体命令见 [SKILL.md](../SKILL.md)。子模块、LFS、外部文档与发行资产以历史 provenance 的覆盖说明为准。

