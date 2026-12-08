# Aircrack-ng：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| aircrack-ng -H / --help | 无捕获/字典 → 帮助 | manpage 明确帮助别名 | [源码](evidence/manpages/aircrack-ng.1.in) |
| aircrack-ng [options] capture-file | 捕获文件和审计选项 → 无线审计状态/候选验证结果 | 完整算法和选项在源码保留；不组合字典恢复命令 | [源码](evidence/manpages/aircrack-ng.1.in) |
| airdecap-ng | 已有捕获与合法已有密钥 → 新解密捕获文件 | 会写输出；保留原件与密钥隐私 | [源码](evidence/manpages/airdecap-ng.1.in) |
| airodump-ng / airmon-ng | 无线接口/驱动 → 空口采集/monitor 模式管理 | 实时采集和网卡改变，非离线分析 | [源码](evidence/README.md) |
| aireplay-ng / airbase-ng | 无线注入/仿 AP 能力入口 | 完整源码保留，仅做能力与行为审阅 | [源码](evidence/README.md) |
| airolib-ng | 本地数据库/密码学预计算资料 | SQLite 是可选依赖；不自动导入真实口令材料 | [源码](evidence/README.md) |

## 本地示例

仅查看 Aircrack-ng 帮助：
```sh
aircrack-ng --help
```
已有捕获优先离线审阅；本包没有切换网卡模式或向无线网络发射数据。

## 固定源码定位

### README.md

- [L51](evidence/README.md#L51) / [上游 L51](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/README.md#L51)：`* Monitoring: Packet capture and export of data to text files for further processing by third party tools.`
- [L52](evidence/README.md#L52) / [上游 L52](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/README.md#L52)：`* Attacking: Replay attacks, deauthentication, fake access points and others via packet injection.`
- [L53](evidence/README.md#L53) / [上游 L53](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/README.md#L53)：`* Testing: Checking WiFi cards and driver capabilities (capture and injection).`
- [L54](evidence/README.md#L54) / [上游 L54](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/README.md#L54)：`* Cracking: WEP and WPA PSK (WPA 1 and 2).`

### manpages/aircrack-ng.1.in

- [L5](evidence/manpages/aircrack-ng.1.in#L5) / [上游 L5](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L5)：`.SH SYNOPSIS`
- [L22](evidence/manpages/aircrack-ng.1.in#L22) / [上游 L22](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L22)：`.I -a <amode>`
- [L25](evidence/manpages/aircrack-ng.1.in#L25) / [上游 L25](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L25)：`.I -e <essid>`
- [L28](evidence/manpages/aircrack-ng.1.in#L28) / [上游 L28](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L28)：`.I -b <bssid> or --bssid <bssid>`
- [L31](evidence/manpages/aircrack-ng.1.in#L31) / [上游 L31](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L31)：`.I -p <nbcpu>`
- [L34](evidence/manpages/aircrack-ng.1.in#L34) / [上游 L34](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L34)：`.I -q`
- [L37](evidence/manpages/aircrack-ng.1.in#L37) / [上游 L37](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L37)：`.I -C <macs> or --combine <macs>`
- [L40](evidence/manpages/aircrack-ng.1.in#L40) / [上游 L40](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L40)：`.I -l <file>`
- [L46](evidence/manpages/aircrack-ng.1.in#L46) / [上游 L46](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L46)：`.I -c`
- [L49](evidence/manpages/aircrack-ng.1.in#L49) / [上游 L49](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L49)：`.I -t`
- [L52](evidence/manpages/aircrack-ng.1.in#L52) / [上游 L52](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L52)：`.I -h`
- [L55](evidence/manpages/aircrack-ng.1.in#L55) / [上游 L55](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/aircrack-ng.1.in#L55)：`.I -d <mask> or --debug <mask>`

### manpages/airdecap-ng.1.in

- [L5](evidence/manpages/airdecap-ng.1.in#L5) / [上游 L5](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L5)：`.SH SYNOPSIS`
- [L13](evidence/manpages/airdecap-ng.1.in#L13) / [上游 L13](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L13)：`.I -H, --help`
- [L16](evidence/manpages/airdecap-ng.1.in#L16) / [上游 L16](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L16)：`.I -l`
- [L19](evidence/manpages/airdecap-ng.1.in#L19) / [上游 L19](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L19)：`.I -b <bssid>`
- [L22](evidence/manpages/airdecap-ng.1.in#L22) / [上游 L22](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L22)：`.I -k <pmk>`
- [L25](evidence/manpages/airdecap-ng.1.in#L25) / [上游 L25](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L25)：`.I -e <essid>`
- [L28](evidence/manpages/airdecap-ng.1.in#L28) / [上游 L28](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L28)：`.I -p <pass>`
- [L31](evidence/manpages/airdecap-ng.1.in#L31) / [上游 L31](https://github.com/aircrack-ng/aircrack-ng/blob/2f393aefda9c8f1b1f2486c14d43d5708fe625e9/manpages/airdecap-ng.1.in#L31)：`.I -w <key>`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
