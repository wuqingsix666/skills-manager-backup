# OWASP Amass：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| amass -h / -version | 无目标 → 帮助/版本 | cmd/amass/main.go 路由入口 | [源码](evidence/cmd/amass/main.go) |
| amass enum -h | 无目标 → enum 帮助 | 与旧版帮助不同 | [源码](evidence/internal/enum/cli.go) |
| assoc / engine / enum / subs / track / viz | 子命令 → 关联、引擎、枚举、查询、跟踪、可视化 | 具体选项读取对应 internal/*/cli.go | [源码](evidence/cmd/amass/main.go) |
| enum -d / -df / -addr / -asn / -cidr | 域/文件/IP/ASN/CIDR → 范围 | 关联结果仍需归属核对 | [源码](evidence/internal/enum/cli.go) |
| enum -config / -engine / -rigid / -include / -exclude | YAML/engine URL/范围限制/数据源选择 | -config 是 YAML，-rigid 禁止范围扩展 | [源码](evidence/internal/enum/cli.go) |
| enum -oA / -dir / -log / -timeout | 输出前缀、目录、日志与无进展分钟数 | 时间单位不是秒 | [源码](evidence/internal/enum/cli.go) |
| engine/api + docs/swagger.yaml | 服务请求 schema → 资产/引擎接口 | 使用前核对认证与当前 schema | [源码](evidence/docs/swagger.yaml) |

## 本地示例

本地帮助查询：
```sh
amass -h
amass enum -h
```
只读已有数据时先核对 subs/track 的参数与存储目标，不自动启动 collection engine。

## 固定源码定位

### docs/swagger.yaml

- [L1](evidence/docs/swagger.yaml#L1) / [上游 L1](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/docs/swagger.yaml#L1)：`basePath: /api/v1`
- [L549](evidence/docs/swagger.yaml#L549) / [上游 L549](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/docs/swagger.yaml#L549)：`swagger: "2.0"`

### cmd/amass/main.go

- [L72](evidence/cmd/amass/main.go#L72) / [上游 L72](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L72)：`fs.BoolVar(&args.Help, "h", false, "Show the program usage message")`
- [L73](evidence/cmd/amass/main.go#L73) / [上游 L73](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L73)：`fs.BoolVar(&args.Help, "help", false, "Show the program usage message")`
- [L74](evidence/cmd/amass/main.go#L74) / [上游 L74](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L74)：`fs.BoolVar(&args.Version, "version", false, "Print the Amass version number")`
- [L136](evidence/cmd/amass/main.go#L136) / [上游 L136](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L136)：`case "assoc":`
- [L138](evidence/cmd/amass/main.go#L138) / [上游 L138](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L138)：`case "engine":`
- [L145](evidence/cmd/amass/main.go#L145) / [上游 L145](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L145)：`case "enum":`
- [L160](evidence/cmd/amass/main.go#L160) / [上游 L160](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L160)：`case "subs":`
- [L162](evidence/cmd/amass/main.go#L162) / [上游 L162](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L162)：`case "track":`
- [L164](evidence/cmd/amass/main.go#L164) / [上游 L164](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/cmd/amass/main.go#L164)：`case "viz":`

### internal/enum/cli.go

- [L96](evidence/internal/enum/cli.go#L96) / [上游 L96](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L96)：`fs.Var(&args.Addresses, "addr", "IPs and ranges (192.168.1.1-254) separated by commas")`
- [L97](evidence/internal/enum/cli.go#L97) / [上游 L97](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L97)：`fs.Var(args.AltWordListMask, "awm", "\"hashcat-style\" wordlist masks for name alterations")`
- [L98](evidence/internal/enum/cli.go#L98) / [上游 L98](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L98)：`fs.Var(&args.ASNs, "asn", "ASNs separated by commas (can be used multiple times)")`
- [L99](evidence/internal/enum/cli.go#L99) / [上游 L99](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L99)：`fs.Var(&args.CIDRs, "cidr", "CIDRs separated by commas (can be used multiple times)")`
- [L100](evidence/internal/enum/cli.go#L100) / [上游 L100](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L100)：`fs.Var(args.Blacklist, "bl", "Blacklist of subdomain names that will not be investigated")`
- [L101](evidence/internal/enum/cli.go#L101) / [上游 L101](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L101)：`fs.Var(args.BruteWordListMask, "wm", "\"hashcat-style\" wordlist masks for DNS brute forcing")`
- [L102](evidence/internal/enum/cli.go#L102) / [上游 L102](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L102)：`fs.Var(args.Domains, "d", "Domain names separated by commas (can be used multiple times)")`
- [L103](evidence/internal/enum/cli.go#L103) / [上游 L103](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L103)：`fs.StringVar(&args.Engine, "engine", "", "URL for the collection engine (Default: http://127.0.0.1:4000)")`
- [L104](evidence/internal/enum/cli.go#L104) / [上游 L104](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L104)：`fs.Var(args.Excluded, "exclude", "Data source names separated by commas to be excluded")`
- [L105](evidence/internal/enum/cli.go#L105) / [上游 L105](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L105)：`fs.Var(args.Included, "include", "Data source names separated by commas to be included")`
- [L106](evidence/internal/enum/cli.go#L106) / [上游 L106](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L106)：`fs.StringVar(&args.Interface, "iface", "", "Provide the network interface to send traffic through")`
- [L107](evidence/internal/enum/cli.go#L107) / [上游 L107](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/enum/cli.go#L107)：`fs.IntVar(&args.MaxDepth, "max-depth", 0, "Maximum number of subdomain labels for brute forcing")`

### internal/subs/cli.go

- [L63](evidence/internal/subs/cli.go#L63) / [上游 L63](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L63)：`fs.BoolVar(&args.Help, "h", false, "Show the program usage message")`
- [L64](evidence/internal/subs/cli.go#L64) / [上游 L64](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L64)：`fs.BoolVar(&args.Help, "help", false, "Show the program usage message")`
- [L65](evidence/internal/subs/cli.go#L65) / [上游 L65](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L65)：`fs.Var(args.Domains, "d", "Domain names separated by commas (can be used multiple times)")`
- [L66](evidence/internal/subs/cli.go#L66) / [上游 L66](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L66)：`fs.BoolVar(&args.Options.DemoMode, "demo", false, "Censor output to make it suitable for demonstrations")`
- [L67](evidence/internal/subs/cli.go#L67) / [上游 L67](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L67)：`fs.BoolVar(&args.Options.IPs, "ip", false, "Show the IP addresses for discovered names")`
- [L68](evidence/internal/subs/cli.go#L68) / [上游 L68](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L68)：`fs.BoolVar(&args.Options.IPv4, "ipv4", false, "Show the IPv4 addresses for discovered names")`
- [L69](evidence/internal/subs/cli.go#L69) / [上游 L69](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L69)：`fs.BoolVar(&args.Options.IPv6, "ipv6", false, "Show the IPv6 addresses for discovered names")`
- [L70](evidence/internal/subs/cli.go#L70) / [上游 L70](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L70)：`fs.BoolVar(&args.Options.ASNTableSummary, "summary", false, "Print Just ASN Table Summary")`
- [L71](evidence/internal/subs/cli.go#L71) / [上游 L71](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L71)：`fs.BoolVar(&args.Options.DiscoveredNames, "names", false, "Print Just Discovered Names")`
- [L72](evidence/internal/subs/cli.go#L72) / [上游 L72](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L72)：`fs.BoolVar(&args.Options.NoColor, "nocolor", false, "Disable colorized output")`
- [L73](evidence/internal/subs/cli.go#L73) / [上游 L73](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L73)：`fs.BoolVar(&args.Options.ShowAll, "show", false, "Print the results for the enumeration index + domains provided")`
- [L74](evidence/internal/subs/cli.go#L74) / [上游 L74](https://github.com/owasp-amass/amass/blob/79299dce87b0085db0f2f4ef3e9c52cccb49f514/internal/subs/cli.go#L74)：`fs.BoolVar(&args.Options.Silent, "silent", false, "Disable all output during execution")`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
