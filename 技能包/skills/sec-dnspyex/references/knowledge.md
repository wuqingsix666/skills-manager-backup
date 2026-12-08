# dnSpyEx 知识与判断规则

## 核心概念

- 磁盘程序集和运行时自解密映像是不同证据，必须注明观察的是哪一份。
- CLR metadata token/IL offset 比渲染后的 C# 行号更稳定。
- Just My Code 过滤可能隐藏系统库路径，应按研究目的选择。
- 编辑方法触及 IL、元数据和可能的强名称/签名，不只是文字修改。

## 决策规则

- 程序集结构和静态逻辑先浏览；只有运行态问题才进入调试。
- 控制流/调用者证据用 IL/token 交叉核验，不仅用反编译 C#。
- 运行时变量保存可能包含机密，输出只保留任务必要证据。

## 本地上游地图

- [README.md](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/README.md)
- [dnSpy/dnSpy/LicenseInfo/GPLv3.txt](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/dnSpy/dnSpy/LicenseInfo/GPLv3.txt)
- [dnSpy/dnSpy/LicenseInfo/CREDITS.txt](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/dnSpy/dnSpy/LicenseInfo/CREDITS.txt)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

