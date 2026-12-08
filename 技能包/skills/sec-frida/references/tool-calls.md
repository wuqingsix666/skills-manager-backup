# Frida 原始工具调用

本文件针对固定提交 `e4767b7e9af033f8b2b1fe02f1808228615d93f1`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 已由本仓确认的接口名称
README 明确列出 `frida`、`frida-ls-devices`、`frida-ps`、`frida-kill`、`frida-trace`、`frida-discover` 等 CLI；Python 包 `frida-tools` 提供 CLI，`frida` 提供 Python 绑定，Node 包也叫 `frida`。

## 本地帮助/发现示例
```text
frida --help
frida-ps --help
frida-ls-devices
```
前两者查询实际安装版本的参数；最后一项枚举可访问设备。不要自动执行 kill、attach、spawn 或 trace。若不存在命令，应报告尚未安装，不能把源码阅读当成工具执行成功。

## 语言绑定与子模块
Python/Node 对设备、Session、Script 的具体调用签名需要读取相应子模块版本。此 skill 保留 `.gitmodules` 中的原始入口，不虚构统一 HTTP/MCP 端点：
- subprojects/frida-gum → https://github.com/frida/frida-gum
- subprojects/frida-core → https://github.com/frida/frida-core
- subprojects/frida-python → https://github.com/frida/frida-python
- subprojects/frida-node → https://github.com/frida/frida-node
- subprojects/frida-tools → https://github.com/frida/frida-tools

## 证据
README.md 的 Frida、Install、CLI tools 与 Apple OSes 段；.gitmodules:1–30 保留各上游组件路径。源码 archive 不自动递归包含子模块。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

