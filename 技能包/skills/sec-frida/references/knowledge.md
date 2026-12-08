# Frida 知识与判断规则

## 核心概念

- 宿主 Session/Script 与进程内 agent 是两层生命周期，卸载/断开会使观察中断。
- 模块+RVA 要在模块加载完成后解析，运行地址受 ASLR 影响。
- 观察、拦截与替换行为边界不同；只读日志不应偷偷改变返回值。
- Frida client 与设备端 server/gadget 的版本和架构需要兼容。

## 决策规则

- 先使用设备/进程发现定位确切对象，再考虑 attach/spawn。
- 所需 API 位于子模块时，读取其记录版本的官方文档/实现，不拼出看似合理的参数。
- Java/ObjC/native 选择由实际运行时决定，Web 页面请求不等于 Java 方法调用。

## 本地上游地图

- [README.md](https://github.com/frida/frida/blob/e4767b7e9af033f8b2b1fe02f1808228615d93f1/README.md)
- [.gitmodules](https://github.com/frida/frida/blob/e4767b7e9af033f8b2b1fe02f1808228615d93f1/.gitmodules)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

