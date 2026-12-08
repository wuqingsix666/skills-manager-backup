# fscan：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| fscan -help / -list-plugins | 无目标 → 帮助/插件清单 | -h 不是帮助 | [源码](evidence/common/flag.go) |
| -h / -hf / -u / -uf / -eh / -ehf / -ep | 主机/URL文件与排除项 | 保持明确范围 | [源码](evidence/common/flag.go) |
| -m / -nobr / -nopoc / -noredis | 扫描模式与部分能力关闭开关 | 不把一个开关当作全部安全限制 | [源码](evidence/common/flag.go) |
| -t / -mt / -rate / -maxpkts / -time / -wt / -gt | 并发、发包与不同层超时 | 作用对象不同 | [源码](evidence/common/flag.go) |
| -o / -f / -perf | 文件/格式与性能统计 | TXT/JSON/CSV 由当前输出实现决定 | [源码](evidence/common/flag.go) |
| NewScanner(Config) / ValidateConfig / ListPlugins / PluginCapabilities | Config/Target/插件名 → Scanner、校验或能力元数据 | 先做配置/插件审阅 | [源码](evidence/pkg/fscan/scanner.go) |
| Scan / ScanReport / ScanEach / ScanWithController | context.Context、Target、回调 → Result/报告/控制器与channel | 这些会执行扫描；取消与回调错误需处理 | [源码](evidence/pkg/fscan/scanner.go) |

## 本地示例

只读取工具帮助：
```sh
fscan -help
```
Go SDK 接口可从 pkg/fscan/scanner.go 离线审阅；不要使用 fscan -h 作为帮助命令。

## 固定源码定位

### common/flag.go

- [L98](evidence/common/flag.go#L98) / [上游 L98](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L98)：`flag.StringVar(&Info.Host, "h", "", i18n.GetText("flag_host"))`
- [L99](evidence/common/flag.go#L99) / [上游 L99](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L99)：`flag.StringVar(&fv.ExcludeHosts, "eh", "", i18n.GetText("flag_exclude_hosts"))`
- [L100](evidence/common/flag.go#L100) / [上游 L100](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L100)：`flag.StringVar(&fv.ExcludeHostsFile, "ehf", "", i18n.GetText("flag_exclude_hosts_file"))`
- [L101](evidence/common/flag.go#L101) / [上游 L101](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L101)：`flag.StringVar(&fv.Ports, "p", config.MainPorts, i18n.GetText("flag_ports"))`
- [L102](evidence/common/flag.go#L102) / [上游 L102](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L102)：`flag.StringVar(&fv.ExcludePorts, "ep", "", i18n.GetText("flag_exclude_ports"))`
- [L103](evidence/common/flag.go#L103) / [上游 L103](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L103)：`flag.StringVar(&fv.HostsFile, "hf", "", i18n.GetText("flag_hosts_file"))`
- [L104](evidence/common/flag.go#L104) / [上游 L104](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L104)：`flag.StringVar(&fv.PortsFile, "pf", "", i18n.GetText("flag_ports_file"))`
- [L109](evidence/common/flag.go#L109) / [上游 L109](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L109)：`flag.StringVar(&fv.ScanMode, "m", "all", i18n.GetText("flag_scan_mode"))`
- [L110](evidence/common/flag.go#L110) / [上游 L110](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L110)：`flag.IntVar(&fv.ThreadNum, "t", 600, i18n.GetText("flag_thread_num"))`
- [L111](evidence/common/flag.go#L111) / [上游 L111](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L111)：`flag.Int64Var(&fv.TimeoutSec, "time", 3, i18n.GetText("flag_timeout"))`
- [L112](evidence/common/flag.go#L112) / [上游 L112](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L112)：`flag.IntVar(&fv.ModuleThreadNum, "mt", 20, i18n.GetText("flag_module_thread_num"))`
- [L113](evidence/common/flag.go#L113) / [上游 L113](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go#L113)：`flag.Int64Var(&fv.GlobalTimeout, "gt", 0, i18n.GetText("flag_global_timeout"))`

### pkg/fscan/scanner.go

- [L64](evidence/pkg/fscan/scanner.go#L64) / [上游 L64](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L64)：`func NewScanner(config Config) *Scanner {`
- [L75](evidence/pkg/fscan/scanner.go#L75) / [上游 L75](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L75)：`func ListPlugins() []PluginInfo {`
- [L106](evidence/pkg/fscan/scanner.go#L106) / [上游 L106](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L106)：`func ValidateConfig(config Config, targets ...Target) error {`
- [L124](evidence/pkg/fscan/scanner.go#L124) / [上游 L124](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L124)：`func PluginCapabilities(name string) []string {`
- [L138](evidence/pkg/fscan/scanner.go#L138) / [上游 L138](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L138)：`func (s *Scanner) Scan(ctx context.Context, targets ...Target) ([]Result, error) {`
- [L144](evidence/pkg/fscan/scanner.go#L144) / [上游 L144](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L144)：`func (s *Scanner) ScanReport(ctx context.Context, targets ...Target) (ScanReport, error) {`
- [L151](evidence/pkg/fscan/scanner.go#L151) / [上游 L151](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L151)：`func (s *Scanner) ScanEach(ctx context.Context, handle ResultHandler, targets ...Target) error {`
- [L159](evidence/pkg/fscan/scanner.go#L159) / [上游 L159](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go#L159)：`func (s *Scanner) ScanWithController(ctx context.Context, targets ...Target) (*ScanController, <-chan ScanReport, <-chan error) {`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
