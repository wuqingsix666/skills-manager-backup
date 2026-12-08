# hashcat 原始工具调用

本文件针对固定提交 `1d25df16cc46d67a2a8207ac285338bced263150`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 本地信息查询
```text
hashcat --version
hashcat --help
hashcat --hash-info
hashcat --backend-info
```
`--backend-info` 查询设备/环境，可能加载设备驱动；不开始口令恢复。`--identify <hashfile>` 返回可能支持的算法；不等于正确模式确认。

## 原始调用形态
`hashcat [options] hash|hashfile ... [dictionary|mask|directory]...`。
关键参数：`-m/--hash-type`、`-a/--attack-mode`、`--session`、`--runtime`、`--status-json`、`-o/--outfile`、`--outfile-json`、`--potfile-path`、`--cache-path`。实际恢复参数由明确任务和格式决定，此处不自动组合攻击命令。

## 版本差异与证据
- docs/hashcat-help.md:12–15：模式、attack mode、帮助和版本。
- 同文:38–43：此快照 `--restore` 只打印恢复会话命令并停止；不要按旧行为宣称直接续跑。
- 同文:44–66：输出、potfile、remove 与缓存；90–96：hash-info/backend-info；134：identify。
- README.md:54–68：完整 help、example hashes 和插件/bridge 文档路径。`--force`、`--remove`、benchmark 与恢复计算均不属于上述查询示例。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

