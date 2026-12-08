# Apktool 原始工具调用

本文件针对固定提交 `0a1c54f7db7a5591ff56b202d522bff79225cb36`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
apktool --help
apktool --version
apktool decode [options] <apk-file>
apktool build [options] <decoded-dir>
```
本地静态解码例：
```text
apktool decode E:/samples/app.apk -o E:/analysis/apk-decoded
```
仅 Manifest 的精简模式：`apktool decode --only-manifest E:/samples/app.apk -o E:/analysis/manifest-only`。输出目录须不存在；不要附加 `-f` 来清理其他结果。

## 固定版本参数
- decode `-s/--no-src`、`-r/--no-res`、`--only-manifest`。
- `-p/--frame-path <dir>`、`-t/--frame-tag <tag>`、`-l/--lib <package:file>`。
- `--res-resolve-mode default|greedy|lazy`、`--keep-broken-res`、`--match-original`。
- `d/decode`、`b/build`、`if/install-framework`、`cf/clean-frameworks`、`lf/list-frameworks`、`pr/publicize-resources` 是真实命令。framework 清理与资源 publicize 会改变文件，不能当成只读查看。

## 证据
README.md:11–13：main=3.x、2.x 维护分支。
brut.apktool/apktool-cli/src/main/java/brut/apktool/Main.java:66–154 定义解码参数，294–353 定义命令和帮助/版本。官网源码位于独立的 iBotPeaches/apktool.org，不宣称已完整包含。

## 原始接口保全

本项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 引用原 E 盘固定源码归档，本技能 upstream 目录只保存来源与清单。需要原始参数时从 [upstream-index.md](upstream-index.md) 和本技能 [read_upstream.py](../scripts/read_upstream.py) 定位；入口调用共享 reader 并核对完整摘要及来源。源码单成员提取只允许项目 research/ 全新子目录、上限 16 MiB；这与上文实际工具的提取/运行参数不同，具体命令见 [SKILL.md](../SKILL.md)。子模块、LFS、外部文档与发行资产以历史 provenance 的覆盖说明为准。

