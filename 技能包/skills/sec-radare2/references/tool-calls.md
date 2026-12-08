# radare2 原始工具调用

本文件针对固定提交 `c75d8ade429ac3999a59681a0d7989cf56c88a96`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生读取命令
```text
r2 -h
rabin2 -s E:/samples/sample.exe
rabin2 -z E:/samples/sample.exe
r2 E:/samples/sample.exe
```
进入 r2 后的静态查询：`iS` 节区、`is` 符号、`aaa` 分析、`afl` 函数、`s sym.main` 定位、`pdf` 函数反汇编、`agf` 图、`px 32` hex、`q` 退出。`aaa` 会改变当前分析状态但不是执行样本。

## r2pipe
原文示例调用 `r2pipe.open(path)`、`r2.cmd("pd 10")`、`r2.quit()`；支持 JSON 的命令可用 `.cmdj()`。使用语言绑定前核对安装与返回结构，不自造 HTTP/MCP。

## 版本与证据
README.md:92–103 给出默认只读、分析与查询；同段 `oo+;w hello` 是写入示例，不能自动照抄。USAGE.md:20–25 明确 -w/-d；32–55 给出 rasm2/rabin2/rafind2/rax2；63–79 给出 r2pipe。完整 man/帮助和插件源保存在上游或其独立仓。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

