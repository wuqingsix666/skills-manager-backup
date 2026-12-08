# radare2 独立分析

## 核心与架构

radare2 是多架构逆向框架和工具集，将 IO、二进制装载、反汇编、分析、图与脚本化连接起来。交互命令通常按前缀族和后缀输出格式组织，必须先检查当前版本帮助。

r2 是交互核心；rabin2 提取二进制元数据，rasm2 汇编/反汇编，rafind2 搜索，rax2 做数值转换。r2pipe 是跨语言命令通道，r2pm 管理外部包；r2ghidra/r2dec 等反编译器不等同基础发行默认能力。

## 输入输出

输入为本地二进制、裸数据或授权调试目标；输出文本/JSON 元数据、反汇编、函数/引用/图、分析项目及显式写入结果。r2 -d 可能启动进程，r2 -w 和 oo+ 允许改文件。

## 运行依赖与版本

C 工具链和构建系统按 INSTALL.md；Windows README 指 meson 与 MSVC/MinGW。r2pipe、r2pm 插件与官方在线书是独立资源，归档不保证全量包含。

## 适用性与限制

aaa 等分析在大文件上开销较高，且不保证识别全部函数或间接调用。命令字符串可包含多命令与执行外部程序能力，自动化时应固定查询，避免直接拼接不可信输入。

## 原始证据

固定提交：`c75d8ade429ac3999a59681a0d7989cf56c88a96`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/README.md)
- [USAGE.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/USAGE.md)
- [INSTALL.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/INSTALL.md)
- [DEVELOPERS.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/DEVELOPERS.md)

