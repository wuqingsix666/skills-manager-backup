# dnSpyEx 原始工具调用

本文件针对固定提交 `1f920a801d63b54d919174a92fc0857baa6b8334`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## GUI 原始能力
本仓 README 定义 Debugger、Assembly Editor、Hex Editor、Other 等界面能力：断点/单步、Locals/Watch/Autos、Call Stack/Threads/Modules、方法编辑、IL 编辑、metadata/PE 高亮与 C# Interactive。

## 读取示例
在 GUI 打开授权程序集，按类型/方法搜索，使用 Analyze 查看调用关系；点反编译代码中的地址跳到 IL/hex。在 hex IL body 中 `F12` 返回高层表示，`Ctrl+F12` 跟随引用。先记录 metadata token 与偏移，再截图或摘录证据。

## 扩展接口
存在公开调试 API 与 C# Interactive，但 API 调用必须查对应快照源码，不能把任意 C# 表达式视为安全只读。此 skill 不虚构 `dnSpy --decompile` 或通用 REST/MCP。编辑/保存模块、导出变量与调试目标执行按任务范围处理。

## 证据
README.md:3–8：非官方延续与 .NET/Unity 能力；Debugger 段明确动态方法限制及 in-memory image；Hex Editor 段定义 F12/Ctrl+F12；Libraries 段列出引擎组件；Building 段指向额外 Unity 仓。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

