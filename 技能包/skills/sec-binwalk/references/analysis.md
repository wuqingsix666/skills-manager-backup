# Binwalk 独立分析

## 核心与架构

Binwalk 通过签名识别嵌入数据，并可提取、carve 或递归扫描结果；熵分析提供分布线索。它擅长拆解固件容器，不替代反编译器或证明加密可破解。

固定版本为 Rust v3；main.rs 组织扫描任务、线程、显示和 JSON，cliparser.rs 用 clap 定义 CLI，signatures/extractors/entropy 等模块分工。可通过 Rust 库集成，原生提取器依赖不一定随主二进制包含。

## 输入输出

输入为固件/二进制文件或 stdin；输出偏移/签名表、JSON 日志、熵图及可选提取文件。仅扫描与 -e/--extract、--carve、--matryoshka 的写入/外部工具行为不同。

## 运行依赖与版本

需要已构建 Rust 发行或 Cargo 环境；可选提取器、图像渲染和 Docker 工作流有额外依赖。Wiki 在 GitHub 独立存储，源码 archive 不保证包括全部教程或第三方解包程序。

## 适用性与限制

误匹配、损坏长度、私有容器、未知压缩和加密会限制输出。递归提取可能快速放大文件数量与磁盘占用；静态扫描本身不执行固件，但提取器仍是程序。

## 原始证据

固定提交：`26713972e3f9f52dc37d4a421c4554b0bd9e82ef`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/README.md)
- [src/cliparser.rs](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/src/cliparser.rs)
- [src/main.rs](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/src/main.rs)

