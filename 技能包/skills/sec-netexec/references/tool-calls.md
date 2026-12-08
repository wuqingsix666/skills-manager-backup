# NetExec：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| nxc --help / nxc --version | 无目标 → 帮助/版本 | 入口以 pyproject 为准 | [源码](evidence/nxc/cli.py) |
| nxc smb --help / nxc ldap --help | 协议 → 协议帮助 | 具体参数由协议 loader 注册 | [源码](evidence/nxc/cli.py) |
| -L / --list-modules / -M / --options / -o | 模块清单、模块名/选项 → 模块元信息或执行配置 | 选中与执行边界分开 | [源码](evidence/nxc/cli.py) |
| target / --exclude-hosts / --skip-self | IP/CIDR/FQDN/文件/XML/.Nessus 与排除 | 输入展开需保持范围 | [源码](evidence/nxc/cli.py) |
| -t / --gfail-limit / --ufail-limit / --fail-limit | 并发与失败认证限额 | 不能替代服务端锁定策略 | [源码](evidence/nxc/cli.py) |
| --log / --no-progress / --debug | 日志路径与输出级别 | debug 可能包含敏感协议内容 | [源码](evidence/nxc/cli.py) |
| -k / --use-kcache / --kdcHost | Kerberos 认证模式与 KDC | 仅映射认证接口，不填写真实认证材料 | [源码](evidence/nxc/cli.py) |

## 本地示例

查看本地帮助，不配置目标：
```sh
nxc --help
nxc smb --help
```
模块文档和源码先离线审阅；本包没有执行认证、凭据操作或远程命令。

## 固定源码定位

### nxc/cli.py

- [L31](evidence/nxc/cli.py#L31) / [上游 L31](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L31)：`generic_group.add_argument("--version", action="store_true", help="Display nxc version")`
- [L32](evidence/nxc/cli.py#L32) / [上游 L32](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L32)：`generic_group.add_argument("-t", "--threads", type=int, dest="threads", default=256, help="set how many concurrent threads to use")`
- [L33](evidence/nxc/cli.py#L33) / [上游 L33](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L33)：`generic_group.add_argument("--timeout", default=None, type=int, help="[DEPRECATED] no longer used, replaced by per-protocol timeouts (--smb-timeout, --ldap-timeout, --dcom-timeout)")`
- [L35](evidence/nxc/cli.py#L35) / [上游 L35](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L35)：`generic_group.add_argument("--exclude-hosts", nargs="+", default=None, metavar="HOST", help="Exclude one or more hosts, IPs, CIDRs or hostnames from the scan")`
- [L41](evidence/nxc/cli.py#L41) / [上游 L41](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L41)：`output_group.add_argument("--log", metavar="LOG", help="export result into a custom file")`
- [L82](evidence/nxc/cli.py#L82) / [上游 L82](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L82)：`mgroup.add_argument("-L", "--list-modules", nargs="?", type=str, const="", help="list available modules")`
- [L94](evidence/nxc/cli.py#L94) / [上游 L94](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L94)：`credential_group.add_argument("--no-bruteforce", action="store_true", help="No spray when using file for username and password (user1 => password1, user2 => password2)")`
- [L96](evidence/nxc/cli.py#L96) / [上游 L96](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L96)：`credential_group.add_argument("--gfail-limit", metavar="LIMIT", type=int, help="max number of global failed login attempts")`
- [L97](evidence/nxc/cli.py#L97) / [上游 L97](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L97)：`credential_group.add_argument("--ufail-limit", metavar="LIMIT", type=int, help="max number of failed login attempts per username")`
- [L98](evidence/nxc/cli.py#L98) / [上游 L98](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py#L98)：`credential_group.add_argument("--fail-limit", metavar="LIMIT", type=int, help="max number of failed login attempts per host")`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
