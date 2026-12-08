# x64dbg 原始工具调用

本文件针对固定提交 `4c8dcc17bcf6eca287da51fbb601510da3336e13`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## GUI 与发行入口
```text
x32\x32dbg.exe
x64\x64dbg.exe
x96dbg.exe
```
前两者分别面向 32/64 位目标；x96dbg 让用户选择架构。README 的 shell extension 注册是可选系统修改，不是查看分析结果的前提。

## 本地读取工作流
打开已授权的既有调试会话后，使用 CPU、Graph、Memory Map、Modules、Call Stack 视图核对地址和调用关系。查看反汇编、寄存器、内存与日志不等于执行 Run、Step 或 Attach；若任务只要求查阅，保持进程执行状态。

## 插件/脚本接口
项目支持插件与内部命令系统；具体命令的参数必须从固定源码或该版本官方帮助查证。此技能不把 `x64dbg --decompile`、`--scan` 等不存在的接口当成原生 CLI，也不宣称自带 MCP。完整源码中的桥接/插件 API 应经 upstream 索引定位后再调用。

## 证据
- README.md:9：Windows 二进制调试、逆向定位及插件支持。
- README.md:21–25：snapshot、x96dbg 与 x32/x64 启动器。
- README.md 的 Credits 段：TitanEngine、Zydis、XEDParse、Scylla 等组件来源。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

