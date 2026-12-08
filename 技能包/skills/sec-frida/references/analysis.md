# Frida 独立分析

## 核心与架构

Frida 是动态插桩工具链；JavaScript agent 在目标进程中观察/操作运行时，宿主通过语言绑定或命令行工具加载脚本并接收消息。它不是独立的静态反编译器。

本仓库主要组织构建与发布，`.gitmodules` 指向 frida-gum（插桩）、frida-core（核心）、frida-python/node 等绑定及 frida-tools CLI。GitHub 源码 archive 保留 gitlink/子模块指针，不能等同递归克隆后的完整子模块源码。

## 输入输出

输入为设备/进程标识、已审阅的插桩脚本与目标函数/地址；输出为消息、跟踪日志、内存观察和运行时事件。输入进程与脚本生命周期必须明确，以免断开后错误复用旧地址。

## 运行依赖与版本

使用预构建发行或目标平台构建产物；Python 绑定和 frida-tools 是不同包，Node 绑定另有发布。Apple 平台构建/附加受代码签名和平台权限约束。准确版本取实际 `--version` 与 release，不凭本仓 README 推断目标已准备好。

## 适用性与限制

附加/加载脚本会影响进程；加壳、加载顺序、权限、反调试及运行时支持影响可观测性。发现 native 地址不能直接拿 Java 方法形式调用。不能把 frida-main 的 archive 说成包含所有 CLI 与 API 实现。

## 原始证据

固定提交：`e4767b7e9af033f8b2b1fe02f1808228615d93f1`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/frida/frida/blob/e4767b7e9af033f8b2b1fe02f1808228615d93f1/README.md)
- [.gitmodules](https://github.com/frida/frida/blob/e4767b7e9af033f8b2b1fe02f1808228615d93f1/.gitmodules)

