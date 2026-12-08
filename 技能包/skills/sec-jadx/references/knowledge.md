# JADX 知识与判断规则

## 核心概念

- --decompilation-mode 有 auto/restructure/simple/fallback，各自输出层级不同。
- --single-class 接受完整类名、raw 或 alias；别名映射必须随结果保留。
- --no-res 与 --no-src 分别控制资源和代码，不能混淆。
- 插件 -P<name>=<value> 是项目自己的命名空间参数，与全局 CLI 不同。

## 决策规则

- 仅需要清单/资源时关闭源码反编译；只查方法则限制类范围。
- 结构化代码可疑时回退字节码证据，不通过静默忽略错误取得漂亮正文。
- --cfg/--raw-cfg/--call-graph 解决图需求；不要自行声称调用图覆盖反射及 native 全部路径。

## 本地上游地图

- [README.md](https://github.com/skylot/jadx/blob/45746868c3d3072288400150c34f5cbdac9bba79/README.md)
- [CONTRIBUTING.md](https://github.com/skylot/jadx/blob/45746868c3d3072288400150c34f5cbdac9bba79/CONTRIBUTING.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

