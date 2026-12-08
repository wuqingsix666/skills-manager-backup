# JADX 独立分析

## 核心与架构

JADX 将 Dalvik 字节码结构化为 Java 表达，并解析 APK 资源；它的资源解析、反混淆命名、Java 输入转换与 Kotlin metadata 处理是相关但不同阶段。转换和优化可能产生失真。

jadx-core 是反编译/分析核心，jadx-cli 和 jadx-gui 是前端，插件负责输入转换、Smali、Kotlin metadata、映射等。命令行可以控制反编译模式、输出格式、线程、图导出和配置。

## 输入输出

输入覆盖 APK、DEX、JAR、CLASS、AAR、AAB、SMALI、XAPK/APKM 等；输出 Java 或 JSON、资源、映射、控制流/调用图和日志。导出 Gradle 工程是重建材料，不意味着可原样构建或签名。

## 运行依赖与版本

README 指运行 Java 11+ 64 位、源码构建 JDK 17+；插件可增添独立依赖。脚本支持与 marketplace 插件以快照/安装版本实际状态为准。不要自动下载/安装插件。

## 适用性与限制

README 明示常常不能反编译 100% 代码。混淆、优化和 native 库需要额外证据；Java 反编译不能还原 C/C++ JNI。保留 ZIP/XML 安全限制；不要为解析失败直接禁用全部安全标志。

## 原始证据

固定提交：`45746868c3d3072288400150c34f5cbdac9bba79`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/skylot/jadx/blob/45746868c3d3072288400150c34f5cbdac9bba79/README.md)
- [CONTRIBUTING.md](https://github.com/skylot/jadx/blob/45746868c3d3072288400150c34f5cbdac9bba79/CONTRIBUTING.md)

