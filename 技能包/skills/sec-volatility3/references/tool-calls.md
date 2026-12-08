# Volatility 3 原始工具调用

本文件针对固定提交 `3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
vol -h
vol windows.info -h
vol -f E:/samples/memory.raw windows.info
```
源码树也有 `python vol.py` 入口，按安装形态选择。最后一项读取授权镜像并输出系统信息，但可能触发Windows符号查询/下载与cache写入；敏感离线环境须先核实符号策略。

## 插件调用
通用形态为 `vol [global options] <plugin> [plugin options]`；每插件 `vol <plugin> -h` 查询真实参数。`-f`/`--single-location`指定单一镜像，多数插件需要。进程/网络/dump插件名与参数以当前help为准，不能套用Volatility2 profile命令。

## 版本与证据
README.md:Quick Start列出vol -h、-f ... windows.info和插件help；Installing说明Python3.8+、stable/develop分支；Symbol Tables说明Windows自动查询与Linux/mac手动生成、首次cache更新。完整源码插件和docs保留在archive，symbol packs与测试镜像为外部release链接。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

