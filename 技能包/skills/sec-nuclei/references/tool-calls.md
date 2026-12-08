# Nuclei：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| nuclei -h | 无目标 → 全量帮助 | 本地元信息 | [源码](evidence/README.md) |
| -u / -l / -im | URL/目标文件 + list/burp/jsonl/yaml/openapi 等格式 | 输入适配；-im 非目标类型过滤 | [源码](evidence/README.md) |
| -t / -w / -validate / -td / -tl | 模板/工作流路径 → 模板执行选择、校验、内容/清单 | -validate 不是漏洞验证；自动更新行为另核对 | [源码](evidence/README.md) |
| -id / -tags / -s / -pt / -et | ID、标签、严重级别、协议与排除模板 | 缩小明确的检测集合 | [源码](evidence/README.md) |
| -rl / -c / -timeout / -retries | 速率、并发、超时与重试 | 实际短名以固定帮助为准 | [源码](evidence/README.md) |
| -j / -jle / -se / -me / -rd | JSONL/SARIF/Markdown 路径与脱敏键 | 结果导出，不应未经许可上传 | [源码](evidence/README.md) |
| -dut / -code / -headless / -ni | 签名限制、执行协议开关、禁用 Interactsh | 改变模板可执行范围与外部交互 | [源码](evidence/README.md) |

## 本地示例

只查看当前安装版本的帮助：
```sh
nuclei -h
```
本地模板先做 YAML/签名/请求审阅；需要执行 -validate 时同时核对该版本更新行为，不能把它描述成漏洞验证。

## 固定源码定位

### README.md

- [L167](evidence/README.md#L167) / [上游 L167](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L167)：`-validate                              validate the passed templates to nuclei`
- [L174](evidence/README.md#L174) / [上游 L174](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L174)：`-dut, -disable-unsigned-templates      disable running unsigned templates or templates with mismatched signature`
- [L209](evidence/README.md#L209) / [上游 L209](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L209)：`-j, -jsonl                    write output in JSONL(ines) format`
- [L220](evidence/README.md#L220) / [上游 L220](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L220)：`-jle, -jsonl-export string    file to export results in JSONL(ine) format`
- [L266](evidence/README.md#L266) / [上游 L266](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L266)：`-ni, -no-interactsh                  disable interactsh server for OAST testing, exclude OAST based templates`
- [L295](evidence/README.md#L295) / [上游 L295](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L295)：`-rl, -rate-limit int               maximum number of requests to send per second (default 150)`
- [L296](evidence/README.md#L296) / [上游 L296](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L296)：`-rld, -rate-limit-duration value   maximum number of requests to send per second (default 1s)`
- [L298](evidence/README.md#L298) / [上游 L298](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L298)：`-rlm, -rate-limit-minute int       maximum number of requests to send per minute (DEPRECATED)`
- [L300](evidence/README.md#L300) / [上游 L300](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L300)：`-c, -concurrency int               maximum number of templates to be executed in parallel (default 25)`
- [L301](evidence/README.md#L301) / [上游 L301](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L301)：`-hbs, -headless-bulk-size int      maximum number of headless hosts to be analyzed in parallel per template (default 10)`
- [L302](evidence/README.md#L302) / [上游 L302](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L302)：`-headc, -headless-concurrency int  maximum number of headless templates to be executed in parallel (default 10)`
- [L309](evidence/README.md#L309) / [上游 L309](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md#L309)：`-timeout int                     time to wait in seconds before timeout (default 10)`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
