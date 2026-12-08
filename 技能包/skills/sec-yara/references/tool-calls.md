# YARA 原始工具调用

本文件针对固定提交 `5e8a8ea41f73e4e24ec91382b7e6a697097b48aa`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI 与合成验证
```text
yara --help
yara --version
yara -s -m E:/rules/demo.yar E:/samples/demo.txt
```
可用规则内容：
```yara
rule SecuritySkillDemo {
  strings:
    $marker = "SECURITY_SKILL_DEMO"
  condition:
    $marker
}
```
合成文件包含该标记时应命中；不执行文件。`-s`显示匹配字符串，`-m`显示metadata（此例未定义metadata）。

## 原始接口
`yara [OPTIONS] RULES_FILE TARGET`；`yarac`预编译会写输出，读取编译规则需`-C`。`-r`递归、`-d name=value`外部变量、`-t`tag、`-i`identifier、`-a`timeout、`-N`不跟随symlink。目录默认不递归。
Python扩展与C API均为独立调用面，需读真实绑定/头文件；不假设原生REST/MCP。

## 证据
README.md:5–6 maintenance；11–42规则结构/平台/绑定。
docs/commandline.rst:7–22调用与编译规则安全、目录/namespace和完整选项；cli/yara.c:169–220原生语法/帮助。source archive保留docs与引擎源码。

## 原始接口保全

本项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 引用原 E 盘固定源码归档，本技能 upstream 目录只保存来源与清单。需要原始参数时从 [upstream-index.md](upstream-index.md) 和本技能 [read_upstream.py](../scripts/read_upstream.py) 定位；入口调用共享 reader 并核对完整摘要及来源。源码单成员提取只允许项目 research/ 全新子目录、上限 16 MiB；这与上文实际工具的提取/运行参数不同，具体命令见 [SKILL.md](../SKILL.md)。子模块、LFS、外部文档与发行资产以历史 provenance 的覆盖说明为准。

