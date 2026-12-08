# Trivy 原始工具调用

本文件针对固定提交 `3f664e55b7b3f636f29d82f38340fd899c96fedc`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI 信息查询
```text
trivy --version
trivy fs --help
trivy image --help
trivy config --help
```
这些用于核对实际安装能力。标准形态：`trivy <target> [--scanners <scanner1,scanner2>] <subject>`。

## 本地扫描形态
README 原例：`trivy fs --scanners vuln,secret,misconfig myproject/`。这读取目录，但 vuln/misconfig 可能需要数据库或规则下载；本包制作未执行该命令。实际离线参数与缓存版本先查当前帮助，不能宣称默认无网络。
镜像扫描 `trivy image <reference>` 可能连接 registry/拉镜像；Kubernetes target 可能访问集群。server/plugin/module/clean/registry 管理命令不能当纯本地读取。

## 证据
README.md:14–33 target/scanner；60–80 形态与例；50–53独立集成组件。
pkg/commands/app.go:68–105注册命令；180–228 根命令。完整参数由源码与帮助保留，不为 GUI 或云服务编造 MCP。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

