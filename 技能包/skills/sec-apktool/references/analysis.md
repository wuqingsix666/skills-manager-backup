# Apktool 独立分析

## 核心与架构

Apktool 将 Android 二进制资源、Manifest 和 DEX 转成可审阅的资源树与 Smali，并可将改动后的工程重新构建 APK。其目标是结构和资源工作流，Java 高层伪源码通常由另一个工具提供。

CLI 入口 brut.apktool/apktool-cli 的 Main.java 按 decode/build/framework 等命令分派；androlib 负责资源/构建，Smali 相关组件处理字节码。3.x 与 2.x 是明确分支边界。

## 输入输出

输入为 APK、匹配的 framework APK 或已解码工程；输出为 AndroidManifest.xml、res、assets、Smali、apktool 元数据、重建 APK 和日志。重建 APK 不是原发行签名制品。

## 运行依赖与版本

需要与版本匹配的 Java 运行时、Apktool CLI/包装脚本，重建还依赖对应 aapt 工具；厂商资源常需配套 framework。具体 Java/构建依赖从归档 Gradle 配置和安装版本核对，README 的官网文档在独立仓。

## 适用性与限制

资源接近原始形式不代表恢复原工程。--match-original 明示会阻止重建；保留坏资源可能要求人工修复。第三方闭源 APK 的分析范围不自动包括分发修改版、签名或安装。

## 原始证据

固定提交：`0a1c54f7db7a5591ff56b202d522bff79225cb36`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/iBotPeaches/Apktool/blob/0a1c54f7db7a5591ff56b202d522bff79225cb36/README.md)
- [brut.apktool/apktool-cli/src/main/java/brut/apktool/Main.java](https://github.com/iBotPeaches/Apktool/blob/0a1c54f7db7a5591ff56b202d522bff79225cb36/brut.apktool/apktool-cli/src/main/java/brut/apktool/Main.java)

