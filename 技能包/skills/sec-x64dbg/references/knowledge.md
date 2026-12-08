# x64dbg 知识与判断规则

## 核心概念

- 软件断点、硬件断点与内存断点的影响不同；选与观察目标最相关的一种。
- 模块 RVA 比绝对 VA 更适合跨 ASLR 会话复现。
- 寄存器含义由调用约定与当前指令时刻决定，不可只凭寄存器名推断参数。
- 内存修改、汇编补丁和执行控制会影响被调试程序，不属于纯读取。

## 决策规则

- 只分析文件结构优先静态逆向；需要实际参数、返回值或解包后内存时再使用动态调试。
- Windows x64 进程不可当作 x86 调试；WOW64 场景明确目标位数。
- 无法稳定复现的观察报告线程、时间与前提，不宣称普遍逻辑。

## 本地上游地图

- [README.md](https://github.com/x64dbg/x64dbg/blob/4c8dcc17bcf6eca287da51fbb601510da3336e13/README.md)
- [.github/CONTRIBUTING.md](https://github.com/x64dbg/x64dbg/blob/4c8dcc17bcf6eca287da51fbb601510da3336e13/.github/CONTRIBUTING.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

