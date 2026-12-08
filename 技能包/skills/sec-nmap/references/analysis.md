# Nmap：项目分析

## 定位与能力范围

网络发现、端口状态、服务/系统识别与 Lua NSE 生态的适配；同时保留 Ncat、Nping、Zenmap 相关源码入口。默认从已有结果和脚本源码建立判断。

## 架构与核心流程

C/C++ 扫描与协议栈结合服务指纹数据库和 Lua NSE。docs/nmap.dtd 定义 XML 输出结构，scripts 与 nselib 提供 NSE 脚本和公共库；GitHub 仓库是官方 SVN 镜像。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | Nmap XML/普通输出、目标/排除范围、服务指纹、NSE 源码、采集权限与网络位置。 |
| 输出 | 主机-协议-端口资产表、状态解释、服务证据/置信度、NSE 行为审阅与采集计划。 |

## 依赖与适配

C/C++ 构建依赖和平台捕获库；某些探测需要原始套接字权限；NSE 依赖 Lua 与随包脚本/数据文件。

## 适用与限制

filtered、open|filtered 和 unreachable 不能合并成 closed；OS/service 指纹是推断。镜像 Star 不是全部用户量；源码包不等于平台安装程序。Nmap 使用定制许可，不能简单当 GPL。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（43 行）：[固定提交原文](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/README.md)。
- [docs/nmap.1](evidence/docs/nmap.1)（2764 行）：[固定提交原文](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1)。
- [docs/nmap.dtd](evidence/docs/nmap.dtd)（362 行）：[固定提交原文](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.dtd)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
