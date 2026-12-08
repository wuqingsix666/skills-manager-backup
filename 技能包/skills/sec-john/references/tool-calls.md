# John the Ripper 原始工具调用

本文件针对固定提交 `302f527093210d46b8d0de5c75245765f17d4806`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 本地能力与状态查询
```text
john
john --list=formats
john --list=format-details
john --status=review
```
无参数 john 打印 usage；前三项不开始真实口令恢复。status 只在既有命名会话存在时有意义，可能显示敏感工作量信息。

## 原始接口
- `--format=NAME[,NAME...]` 指定 format。
- `--session=NAME` 创建会话；`--restore[=NAME]` 恢复中断会话；`--status[=NAME]` 查询状态。
- `--show` 显示恢复口令；`--show=formats` 解析哈希并显示 JSON 元信息；`--show=invalid` 显示输入中无效行。不要在公开输出里展示真实口令。
- wordlist/规则/外部模式、*2john 提取器具体参数查相应 doc 与脚本帮助，不能声称存在统一解密 API/MCP。

## 证据
README.md 的 How to use 与 Documentation 段指向完整资料。
doc/OPTIONS:4–15 明确无参数 usage 和有有效文件时默认恢复；200–220 会话/状态；247–263 show 变体；482 起 format；672–731 能力列表。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

