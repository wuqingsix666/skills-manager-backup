# ILSpy 独立分析

## 核心与架构

ILSpy 将 .NET 元数据与 IL 解析成语义模型，再重建 C# 表达；同一反编译引擎被桌面 UI、ilspycmd、PowerShell 和 NuGet 消费。GUI 的导航与 CLI 的导出并非同一套参数。

ICSharpCode.Decompiler 提供引擎，ILSpy 是桌面前端，ICSharpCode.ILSpyCmd 提供命令行，另有 PowerShell 与 IDE 集成。此固定快照的桌面 UI 已使用 Avalonia，跨 Windows/Linux/macOS，不沿用旧 WPF-only 印象。

## 输入输出

输入为 .NET 程序集和可选 PDB/引用程序集；输出 C#、IL、项目、资源、PDB、元数据表/调试信息及图。--json 仅支持部分元数据/PDB 转储，并非所有反编译输出。

## 运行依赖与版本

README 在快照中区分 .NET 10.0 运行/构建与 .NET 11.0 测试 SDK，部分项目仍 net472。运行 release 的需求应按制品核对。测试子模块 ILSpy-Tests、NuGet 包与发行二进制不自动包含在源码 ZIP。

## 适用性与限制

混淆、NativeAOT 与依赖缺失可能限制高层恢复；ReadyToRun 支持不等于任意 native 代码反编译。将代码导出为项目会创建文件，不会自动运行程序集。读取不应触发从 NuGet feed 或在线服务取包。

## 原始证据

固定提交：`df79031e93966c7615e7f15c0ef0496cb992aa49`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/README.md)
- [ICSharpCode.ILSpyCmd/README.md](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/ICSharpCode.ILSpyCmd/README.md)
- [doc/third-party-notices.txt](https://github.com/icsharpcode/ILSpy/blob/df79031e93966c7615e7f15c0ef0496cb992aa49/doc/third-party-notices.txt)

