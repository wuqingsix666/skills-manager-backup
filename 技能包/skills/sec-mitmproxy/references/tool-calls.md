# mitmproxy：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| mitmproxy / mitmdump / mitmweb --help | 无目标 → 三种前端帮助 | 选择交互/批处理/Web UI | [源码](evidence/mitmproxy/tools/main.py) |
| --options / --commands / --set | 元信息/选项名=值 → 可用选项、命令与配置 | options 与 commands 是不同接口 | [源码](evidence/mitmproxy/tools/cmdline.py) |
| -r / -w / -n | flow 文件输入/输出、禁用代理服务 | 读文件不同于客户端回放 | [源码](evidence/mitmproxy/tools/cmdline.py) |
| -m / --listen-host / -p | mode、监听地址/端口 | 实时代理的连接边界 | [源码](evidence/mitmproxy/tools/cmdline.py) |
| -s | addon Python 路径 | 加载脚本会执行本地代码，先审阅 | [源码](evidence/mitmproxy/tools/cmdline.py) |
| -C / -S | 客户端/服务端回放 flow 文件 | 不是离线只读开关 | [源码](evidence/mitmproxy/tools/cmdline.py) |

## 本地示例

帮助与本地 flow 审阅（flow 文件由用户提供）：
```sh
mitmdump --help
mitmdump -nr saved-flows.mitm
```
第二条禁用代理服务并读取已有 flow，不使用客户端回放参数。

## 固定源码定位

### mitmproxy/tools/cmdline.py

- [L12](evidence/mitmproxy/tools/cmdline.py#L12) / [上游 L12](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L12)：`"--options",`
- [L17](evidence/mitmproxy/tools/cmdline.py#L17) / [上游 L17](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L17)：`"--commands",`
- [L22](evidence/mitmproxy/tools/cmdline.py#L22) / [上游 L22](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L22)：`"--set",`
- [L53](evidence/mitmproxy/tools/cmdline.py#L53) / [上游 L53](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L53)：`opts.make_parser(parser, "rfile", metavar="PATH", short="r")`
- [L54](evidence/mitmproxy/tools/cmdline.py#L54) / [上游 L54](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L54)：`opts.make_parser(parser, "scripts", metavar="SCRIPT", short="s")`
- [L57](evidence/mitmproxy/tools/cmdline.py#L57) / [上游 L57](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L57)：`opts.make_parser(parser, "save_stream_file", metavar="PATH", short="w")`
- [L64](evidence/mitmproxy/tools/cmdline.py#L64) / [上游 L64](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L64)：`opts.make_parser(group, "server", short="n")`
- [L82](evidence/mitmproxy/tools/cmdline.py#L82) / [上游 L82](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L82)：`opts.make_parser(group, "client_replay", metavar="PATH", short="C")`
- [L86](evidence/mitmproxy/tools/cmdline.py#L86) / [上游 L86](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L86)：`opts.make_parser(group, "server_replay", metavar="PATH", short="S")`
- [L87](evidence/mitmproxy/tools/cmdline.py#L87) / [上游 L87](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L87)：`opts.make_parser(group, "server_replay_kill_extra")`
- [L88](evidence/mitmproxy/tools/cmdline.py#L88) / [上游 L88](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L88)：`opts.make_parser(group, "server_replay_extra")`
- [L89](evidence/mitmproxy/tools/cmdline.py#L89) / [上游 L89](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py#L89)：`opts.make_parser(group, "server_replay_reuse")`

### mitmproxy/tools/main.py

- [L28](evidence/mitmproxy/tools/main.py#L28) / [上游 L28](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/main.py#L28)：`# also reduce log verbosity if --options or --commands is passed,`
- [L146](evidence/mitmproxy/tools/main.py#L146) / [上游 L146](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/main.py#L146)：`def mitmproxy(args=None) -> int | None:  # pragma: no cover`
- [L153](evidence/mitmproxy/tools/main.py#L153) / [上游 L153](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/main.py#L153)：`def mitmdump(args=None) -> int | None:  # pragma: no cover`
- [L170](evidence/mitmproxy/tools/main.py#L170) / [上游 L170](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/main.py#L170)：`def mitmweb(args=None) -> int | None:  # pragma: no cover`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
