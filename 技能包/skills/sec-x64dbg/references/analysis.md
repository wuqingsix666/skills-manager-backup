# x64dbg 独立分析

## 核心与架构

x64dbg 是 Windows 用户态调试器，核心价值是把指令、线程、寄存器、堆栈和进程内存放进同一观察上下文；它证明某次运行实际发生了什么，不自动证明所有路径都安全。

项目提供 x32dbg/x64dbg 前端与桥接、调试核心和插件体系。README 列出 TitanEngine 调试、Zydis 反汇编、XEDParse/asmjit 汇编与 Scylla 导入重建组件；这些外部组件有各自来源与版本。

## 输入输出

输入为本地 Windows PE 与运行中的授权进程、符号和调试数据库；输出为 GUI 观察结果、注释/断点数据库、日志、内存转储或显式保存的补丁文件。转储可能包含用户数据与凭据，不应无关外发。

## 运行依赖与版本

需要相应 Windows 架构的预构建 snapshot 或已完成构建的程序。源码 archive 不含全部运行依赖和 release 成品；插件须核验兼容性，不能把 README 的组件引用视为已随包安装。

## 适用性与限制

用户态观察不覆盖内核、远程设备或全部时序。反调试、异常处理、JIT 与自修改代码可能改变执行；动态执行结果与静态反汇编要分别记录。GUI 名称以已安装版本为准。

## 原始证据

固定提交：`4c8dcc17bcf6eca287da51fbb601510da3336e13`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/x64dbg/x64dbg/blob/4c8dcc17bcf6eca287da51fbb601510da3336e13/README.md)
- [.github/CONTRIBUTING.md](https://github.com/x64dbg/x64dbg/blob/4c8dcc17bcf6eca287da51fbb601510da3336e13/.github/CONTRIBUTING.md)

