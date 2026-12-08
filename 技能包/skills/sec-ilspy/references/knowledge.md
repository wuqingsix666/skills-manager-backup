# ILSpy 知识与判断规则

## 核心概念

- metadata token 与完整类型/成员名是不同定位方式；token 随程序集版本变化。
- -il 保留字节码视角，有助校验结构化 C#。
- PDB 是可选辅助证据，生成的新 PDB 不能冒充原发布 PDB。
- --json 只配合 --dump-table/--dump-pdb，不能套给任意输出。

## 决策规则

- 查程序集结构先 list/元数据，再局部反编译，减少大工程噪声。
- 遇到歧义用 IL 与 metadata token 做复核，不凭高层语法确定原代码。
- 仅需静态浏览无需 dnSpy 动态调试或运行程序集。

## 本地上游地图

- [README.md](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/README.md)
- [ICSharpCode.ILSpyCmd/README.md](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/ICSharpCode.ILSpyCmd/README.md)
- [doc/third-party-notices.txt](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/doc/third-party-notices.txt)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

