# Volatility 3 独立分析

## 核心与架构

Volatility 3 从离线RAM样本重建系统对象和运行时状态；layer表示地址翻译/存储，symbol table解释结构，plugins消费这些抽象。提取的是采集时可恢复证据，不是实时监控。

Python框架基于automagic、layers、symbols、plugins与renderer组织；3是对2的重写。默认develop与stable分支不同；CLI vol（源仓入口vol.py）支持每插件帮助与配置。

## 输入输出

输入为内存镜像、匹配符号和插件参数；输出表格/可选结构化renderer、对象偏移、进程/模块/网络等记录与显式dump文件。镜像和dump可能含口令、密钥与私人内容。

## 运行依赖与版本

README要求Python3.8+，具体插件可有额外依赖。Windows symbols可自动查询/下载/缓存，Linux/mac通常需dwarf2json等工具手动生成；外部symbol packs、测试数据和内存镜像不随源码archive提供。

## 适用性与限制

采集完整性、时间变化、版本/符号不匹配和损坏影响结果。某插件为空不能证明无对象或无恶意行为。Volatility2的profile与插件名不应直接用于3。

## 原始证据

固定提交：`3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/README.md)
- [vol.py](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/vol.py)
- [volatility3/framework/plugins/windows/info.py](https://github.com/volatilityfoundation/volatility3/blob/3fcb731e0ba5b6c4e90f19445a10f9da2bba02a4/volatility3/framework/plugins/windows/info.py)

