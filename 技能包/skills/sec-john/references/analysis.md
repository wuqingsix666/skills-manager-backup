# John the Ripper 独立分析

## 核心与架构

John jumbo 对大量离线哈希、加密文件与协议提取格式验证候选口令。单一 john 命令调度不同 format；辅助 *2john 将文件/记录转换成可载入数据，因此格式识别是关键。

C 核心与 CPU/OpenMP/OpenCL 等 format 实现配合候选模式、规则引擎和外部过滤；run 目录有辅助脚本与配置，doc/OPTIONS、MODES、RULES、CONFIG 解释语义。jumbo 与 core 发行能力不能互换。

## 输入输出

输入为支持哈希或提取器输出、可选候选源/配置；输出为状态、日志、potfile、恢复结果与会话文件。--show 会显示已恢复口令；--show=formats 解析元信息，与通用查看结果不同。

## 运行依赖与版本

需要已构建对应 jumbo 的 john 与其运行配置；OpenCL/某些提取器依赖可选库、Python/Perl 等。release 二进制、GPU 驱动和外部 wordlist 不由源码 ZIP 自动提供。

## 适用性与限制

无选项传有效哈希会进入默认恢复流程，不是安全的识别接口。摘要可能对应多个 format；自动检测应结合来源核实。输出明文、pot 与日志可能含机密。

## 原始证据

固定提交：`302f527093210d46b8d0de5c75245765f17d4806`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/README.md)
- [doc/OPTIONS](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/OPTIONS)
- [doc/MODES](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/MODES)
- [doc/RULES](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/RULES)
- [doc/CONFIG](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/CONFIG)

