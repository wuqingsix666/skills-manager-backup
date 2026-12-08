# Wireshark：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| tshark -h / -v | 无文件 → 帮助/版本 | 离线元信息 | [源码](evidence/doc/man_pages/tshark.adoc) |
| tshark -r / -n / -Y | 捕获文件、禁用名称解析、display filter → 已解析包 | -n 防止分析时名称解析联网 | [源码](evidence/doc/man_pages/tshark.adoc) |
| tshark -T fields -e / -T json | 字段名/格式 → TSV/JSON 等结果 | 用 -G fields 核对实际字段名 | [源码](evidence/doc/man_pages/tshark.adoc) |
| tshark -G fields / -G protocols | 无目标 → 字段/协议清单 | 当前版本的字段注册表 | [源码](evidence/doc/man_pages/tshark.adoc) |
| capinfos | 本地捕获文件 → 包数、时间、封装等元信息 | 先评估采集质量 | [源码](evidence/doc/man_pages/capinfos.adoc) |
| dumpcap / editcap / mergecap / text2pcap | 采集或转换入口 | dumpcap 会采集；转换会写新文件，避免覆盖原件 | [源码](evidence/README.md) |

## 本地示例

只读本地捕获文件，禁止名称解析：
```sh
tshark -h
capinfos saved-capture.pcapng
tshark -n -r saved-capture.pcapng -Y dns -T fields -e frame.number -e dns.qry.name
```
文件名是用户已有样本；这些示例不启动实时抓包。

## 固定源码定位

### README.md

- [L9](evidence/README.md#L9) / [上游 L9](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L9)：`The Wireshark distribution also comes with TShark, which is a`
- [L71](evidence/README.md#L71) / [上游 L71](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L71)：`make the Wireshark and TShark executables setuid root, or to run them as`
- [L182](evidence/README.md#L182) / [上游 L182](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L182)：`Wireshark bugs and the output of ʼtshark -vʼ for TShark bugs;`
- [L188](evidence/README.md#L188) / [上游 L188](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L188)：`Wireshark from the command line, or TShark, if you ran`
- [L189](evidence/README.md#L189) / [上游 L189](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L189)：`TShark, and the sequence of operations you performed that`
- [L214](evidence/README.md#L214) / [上游 L214](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/README.md#L214)：`TShark rather than Wireshark, use "tshark" as the first argument to`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。

### 已核对的 doc/man_pages/tshark.adoc

- [L109](evidence/doc/man_pages/tshark.adoc#L109) / [固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/tshark.adoc#L109)：`*-r* option was specified).`
- [L1720](evidence/doc/man_pages/tshark.adoc#L1720) / [固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/tshark.adoc#L1720)：`*-n* option.`

### 已核对的 doc/man_pages/capinfos.adoc

- [L2](evidence/doc/man_pages/capinfos.adoc#L2) / [固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/capinfos.adoc#L2)：`= capinfos(1)`
- [L10](evidence/doc/man_pages/capinfos.adoc#L10) / [固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/capinfos.adoc#L10)：`capinfos - Prints information about capture files`
- [L12](evidence/doc/man_pages/capinfos.adoc#L12) / [固定上游](https://github.com/wireshark/wireshark/blob/3184f8909009b27579f3c2e2601e26049e113362/doc/man_pages/capinfos.adoc#L12)：`== SYNOPSIS`
