# Ghidra 独立分析

## 核心与架构

Ghidra 把输入加载为带地址空间、内存块、符号和数据类型的 Program 数据库，再由分析器建立指令、函数和引用；反编译器在这些事实之上生成高层表达。类型修正会改变伪代码，应保存修正依据。

Java 为主要应用框架，处理器语言规格与装载器支持多架构/多格式；CodeBrowser 供交互分析，Headless Analyzer 支持批处理，Java/Python 脚本与 PyGhidra 提供扩展。GUI 工程、服务器协作和无头运行不是同一种接口。

## 输入输出

输入为 PE/ELF/Mach-O 等可执行文件、库、裸二进制及已有工程；输出为 Ghidra 工程、反汇编/伪代码视图、符号/类型标注、脚本结果和分析日志。伪代码不是逐字源码恢复。

## 运行依赖与版本

固定快照 README 要求运行 JDK 25 64 位；源码构建要求 Gradle 9.1.0+、Python 3.9–3.14 和平台原生构建工具。release ZIP 才是预构建分发，源码 ZIP 不能当作已安装产品。外部依赖、扩展和 release 二进制不由本包提供。

## 适用性与限制

优化、混淆、错误类型、间接分支及壳会影响分析；没有运行轨迹不能声称路径实际执行。脚本可修改工程和访问文件，应先审阅脚本。Headless -readOnly 限制工程写回，不是对任意脚本的操作系统沙箱。

## 原始证据

固定提交：`c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/README.md)
- [GhidraDocs/GettingStarted.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/GhidraDocs/GettingStarted.md)
- [Ghidra/Features/Base/src/main/help/help/topics/HeadlessAnalyzer/HeadlessAnalyzer.htm](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/Ghidra/Features/Base/src/main/help/help/topics/HeadlessAnalyzer/HeadlessAnalyzer.htm)
- [Ghidra/Features/PyGhidra/README.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/Ghidra/Features/PyGhidra/README.md)

