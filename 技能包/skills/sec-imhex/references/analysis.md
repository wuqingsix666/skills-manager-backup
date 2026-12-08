# ImHex 独立分析

## 核心与架构

ImHex 将 hex editor、数据统计、模式语言、搜索、差异与可视化视图组合在同一文件上下文。Pattern Language 描述结构并高亮字节，不能凭解析成功证明格式假设正确。

C++ 核心与 libimhex 向插件开放 API/Content Registry；UI 和功能由插件构成。PatternLanguage 与 ImHex-Patterns 是独立仓库，后者提供格式模式/魔数等；content updater 会联网取资源，源码 archive 不等于它们全量安装。

## 输入输出

输入为二进制文件/provider 数据、pattern 程序与比较样本；输出为结构化字段、字节位置、搜索/差异、可视化和显式保存的编辑结果。Data processor 可在显示前变换数据，必须注明观察的是原始还是变换后。

## 运行依赖与版本

官方发行、支持的图形环境及插件/pattern 版本需要匹配；源码编译要求以固定 README 构建段为准，不能默认所有 C++ 编译器支持。插件 SDK、外链 pattern 数据库和 release 文件可能需要另行准备。

## 适用性与限制

模式语言和插件是可执行扩展，阅读来源并限制到任务所需操作。高熵可能是压缩或加密；差异匹配受插入/删除影响。此技能不把 GUI 当成带统一扫描参数的 CLI。

## 原始证据

固定提交：`34483cb90527cd71c92049ef3b1b2cc27936a1d4`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/WerWolv/ImHex/blob/34483cb90527cd71c92049ef3b1b2cc27936a1d4/README.md)
- [PLUGINS.md](https://github.com/WerWolv/ImHex/blob/34483cb90527cd71c92049ef3b1b2cc27936a1d4/PLUGINS.md)

