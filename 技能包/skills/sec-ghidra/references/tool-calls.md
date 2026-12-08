# Ghidra 原始工具调用

本文件针对固定提交 `c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原始接口
GUI 启动入口为 `ghidraRun` / Windows `ghidraRun.bat`；PyGhidra 为 `support/pyghidraRun` / `.bat`。CodeBrowser 中导入、自动分析、Listing、Decompiler 和 Script Manager 是主要界面。

Headless 语法（原始名称与大小写）：
```text
analyzeHeadless <project_location> <project_name> [-import <file> | -process <project_file>] [-preScript <ScriptName> [arg...]] [-postScript <ScriptName> [arg...]] [-readOnly] [-noanalysis] [-processor <languageID>] [-cspec <compilerSpecID>] [-analysisTimeoutPerFile <seconds>]
```

## 本地只读检查示例
```text
support/analyzeHeadless E:/analysis-projects review -process sample.exe -readOnly -noanalysis
```
该例读取已经存在的工程程序，要求工程与程序名确实存在；不会自动导入样本。`-noanalysis` 跳过自动分析，若需要分析结果应明确去掉。`-overwrite`、`-deleteProject`、`-commit` 和脚本执行属于另一个有写入影响的选择，不能由例子推定授权。

## 版本和证据
- README.md:27–37：JDK、release、GUI/PyGhidra 入口。
- Ghidra/Features/Base/src/main/help/help/topics/HeadlessAnalyzer/HeadlessAnalyzer.htm:42–67：无头参数；89–95：完整安装说明位于 support/analyzeHeadlessREADME.html。
- 完整细节以安装版本的帮助和脚本 API 为准；本项目本身不提供通用 MCP 服务。

## 原始接口保全

本项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 引用原 E 盘固定源码归档，本技能 upstream 目录只保存来源与清单。需要原始参数时从 [upstream-index.md](upstream-index.md) 和本技能 [read_upstream.py](../scripts/read_upstream.py) 定位；入口调用共享 reader 并核对完整摘要及来源。源码单成员提取只允许项目 research/ 全新子目录、上限 16 MiB；这与上文实际工具的提取/运行参数不同，具体命令见 [SKILL.md](../SKILL.md)。子模块、LFS、外部文档与发行资产以历史 provenance 的覆盖说明为准。

