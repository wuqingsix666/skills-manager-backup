# dnSpyEx 独立分析

## 核心与架构

dnSpyEx 是原 dnSpy 的非官方延续，组合 .NET 反编译器、调试器、程序集/IL 编辑器和十六进制视图。与纯静态浏览器相比，它可观察执行时的 CLR 状态，也可主动改变程序集。

README 列出的 ILSpy 引擎负责反编译，Roslyn 负责 C#/VB 编译，dnlib 读写元数据，ClrMD 补充低层调试信息；C# Interactive 与公开扩展 API 提供自动化。外部组件和 Unity Mono 需分别匹配版本。

## 输入输出

输入为磁盘 .NET/Unity 程序集、可附加进程、内存映像与调试配置；输出为反编译视图、调试事件/变量、断点/tracepoint、导出项目或修改后的程序集。

## 运行依赖与版本

以预构建发行的 Windows/运行时要求为准；README 源码构建使用递归子模块和 build.ps1/dotnet。Unity 场景指向独立 dnSpyEx/dnSpy-Unity-mono。仓库 archive 不是完整递归构建树。

## 适用性与限制

动态模块可调试但 README 明示动态方法受 CLR 限制。表达式求值、C# Interactive、方法编辑和补丁都可能执行/改写逻辑，不能被包装为只读观察。反编译项目不等于原始源码。

## 原始证据

固定提交：`1f920a801d63b54d919174a92fc0857baa6b8334`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/README.md)
- [dnSpy/dnSpy/LicenseInfo/GPLv3.txt](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/dnSpy/dnSpy/LicenseInfo/GPLv3.txt)
- [dnSpy/dnSpy/LicenseInfo/CREDITS.txt](https://github.com/dnSpyEx/dnSpy/blob/1f920a801d63b54d919174a92fc0857baa6b8334/dnSpy/dnSpy/LicenseInfo/CREDITS.txt)

