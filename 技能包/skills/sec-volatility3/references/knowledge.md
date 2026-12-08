# Volatility 3 知识与判断规则

## 核心概念

- layer负责地址翻译，symbols定义结构，插件依赖requirements；缺任一层会失败。
- symbol table必须与内核/模块版本匹配，名称相似不够。
- 链表遍历与扫描可能看见不同对象，需解释残留/终止/隐藏等候选。
- 采集时间与对象时间不同，地址/PID可能复用，不能只凭一列定时间线。

## 决策规则

- 先确认系统信息与符号，再收集具体证据。
- 错误requirements是覆盖失败，不是取证结论；保存完整诊断。
- 原镜像只读，导出使用新目录；网络符号下载与外发镜像是不同授权动作。

## 本地上游地图

- [README.md](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/README.md)
- [vol.py](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/vol.py)
- [volatility3/plugins/windows/info.py](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/volatility3/plugins/windows/info.py)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

