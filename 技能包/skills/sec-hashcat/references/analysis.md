# hashcat 独立分析

## 核心与架构

hashcat 对离线哈希或受支持容器验证候选口令，利用 CPU/GPU 后端批量计算。其速度取决于算法成本、设备、候选空间和格式；不可逆哈希不是被数学“反译”为明文。

核心负责模式模块、候选生成、调度、设备后端和状态；CUDA/HIP/Metal/OpenCL 支持不同平台。固定快照还含 assimilation bridge、generic feeds 与 plugin 开发接口，插件/桥接可执行宿主代码，不是纯数据。

## 输入输出

输入为支持的哈希记录/容器提取值与可选候选源/规则；输出状态、恢复结果、potfile、会话/restore 与日志。输出可能包含真实口令，--show 会暴露已恢复结果，不作为通用演示。

## 运行依赖与版本

需要已构建 hashcat、匹配设备驱动与计算后端；部分模式需外部提取器或插件。源码 ZIP 不是 GPU 驱动或数据库；README 的模式数量描述只适用于该快照。

## 适用性与限制

输入格式可对应多个算法；--identify 只显示支持候选，不证明实际来源。GPU快不等于能遍历高熵密钥。--force/--self-test-disable 会降低校验，不能作为正常报错解决方案。该快照 --restore 的语义已不是直接恢复执行。

## 原始证据

固定提交：`1d25df16cc46d67a2a8207ac285338bced263150`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/README.md)
- [docs/hashcat-help.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-help.md)
- [docs/hashcat-example-hashes.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-example-hashes.md)
- [docs/hashcat-plugin-development-guide.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-plugin-development-guide.md)
- [docs/hashcat-assimilation-bridge.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-assimilation-bridge.md)

