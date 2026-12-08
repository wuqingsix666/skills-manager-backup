# JADX 原始工具调用

本文件针对固定提交 `45746868c3d3072288400150c34f5cbdac9bba79`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## CLI/GUI
```text
jadx[-gui] [command] [options] <input files>
jadx --version
jadx --help
jadx plugins --list
```
本地授权文件的静态导出示例：
```text
jadx -d E:/analysis/jadx-output --single-class com.example.MainActivity E:/samples/app.apk
```
这会创建输出目录，但不执行 APK。输出目录应是新目录。

## 关键原始参数
- `-d/--output-dir`、`-ds/--output-dir-src`、`-dr/--output-dir-res`。
- `-r/--no-res`、`-s/--no-src`、`--output-format java|json`。
- `--decompilation-mode auto|restructure|simple|fallback`、`--show-bad-code`。
- `--mappings-path`、`--mappings-mode` 与 `--deobf` 控制命名与映射。
- `--cfg`、`--raw-cfg`、`--call-graph dot|json` 保存图。
- `plugins --install/--install-jar/--update` 会下载或改变本地插件状态，不能因只读查询任务自动执行。

## 证据
README.md:14–33：能力、错误边界、GUI 检索；47–57：启动与 Java；89–96：源码构建；Usage 到 Plugin options 段保留完整参数与环境变量。Windows 使用 bin 下 `.bat` 入口。无原生通用 MCP 的声明。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

