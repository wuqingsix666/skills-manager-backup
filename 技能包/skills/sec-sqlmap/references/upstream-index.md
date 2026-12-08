# 上游离线知识库索引

来源：https://github.com/sqlmapproject/sqlmap；固定提交：`1b1f93ae5cba83e2596fad2e5d1313db1be60e39`。

完整源码档案：[source-1b1f93ae5cba.zip](../upstream/source-1b1f93ae5cba.zip)；共 861 个文件。
已展开 54 个文档、技能、许可证或调用接口文件，均保留原始内容。

全部路径及映射见 [readable-files.json](../upstream/readable-files.json)，完整仓库文件列表见 [file-inventory.json](../upstream/file-inventory.json)。

## 快速入口

- [README.md](../references/upstream/README.md)
- [.github/CODE_OF_CONDUCT.md](../references/upstream/.github/CODE_OF_CONDUCT.md)
- [.github/CONTRIBUTING.md](../references/upstream/.github/CONTRIBUTING.md)
- [.github/ISSUE_TEMPLATE/bug_report.md](../references/upstream/.github/ISSUE_TEMPLATE/bug_report.md)
- [.github/ISSUE_TEMPLATE/feature_request.md](../references/upstream/.github/ISSUE_TEMPLATE/feature_request.md)
- [LICENSE](../references/upstream/LICENSE)
- [data/procs/README.txt](../references/upstream/data/procs/README.txt)
- [data/shell/README.txt](../references/upstream/data/shell/README.txt)
- [data/udf/README.txt](../references/upstream/data/udf/README.txt)
- [doc/ARCHITECTURE.md](../references/upstream/doc/ARCHITECTURE.md)
- [doc/CHANGELOG.md](../references/upstream/doc/CHANGELOG.md)
- [doc/THANKS.md](../references/upstream/doc/THANKS.md)
- [doc/THIRD-PARTY.md](../references/upstream/doc/THIRD-PARTY.md)
- [doc/translations/README-ar-AR.md](../references/upstream/doc/translations/README-ar-AR.md)
- [doc/translations/README-bg-BG.md](../references/upstream/doc/translations/README-bg-BG.md)
- [doc/translations/README-bn-BD.md](../references/upstream/doc/translations/README-bn-BD.md)
- [doc/translations/README-ckb-KU.md](../references/upstream/doc/translations/README-ckb-KU.md)
- [doc/translations/README-de-DE.md](../references/upstream/doc/translations/README-de-DE.md)
- [doc/translations/README-es-MX.md](../references/upstream/doc/translations/README-es-MX.md)
- [doc/translations/README-fa-IR.md](../references/upstream/doc/translations/README-fa-IR.md)
- [doc/translations/README-fr-FR.md](../references/upstream/doc/translations/README-fr-FR.md)
- [doc/translations/README-gr-GR.md](../references/upstream/doc/translations/README-gr-GR.md)
- [doc/translations/README-hr-HR.md](../references/upstream/doc/translations/README-hr-HR.md)
- [doc/translations/README-id-ID.md](../references/upstream/doc/translations/README-id-ID.md)
- [doc/translations/README-in-HI.md](../references/upstream/doc/translations/README-in-HI.md)
- [doc/translations/README-it-IT.md](../references/upstream/doc/translations/README-it-IT.md)
- [doc/translations/README-ja-JP.md](../references/upstream/doc/translations/README-ja-JP.md)
- [doc/translations/README-ka-GE.md](../references/upstream/doc/translations/README-ka-GE.md)
- [doc/translations/README-ko-KR.md](../references/upstream/doc/translations/README-ko-KR.md)
- [doc/translations/README-nl-NL.md](../references/upstream/doc/translations/README-nl-NL.md)
- [doc/translations/README-pl-PL.md](../references/upstream/doc/translations/README-pl-PL.md)
- [doc/translations/README-pt-BR.md](../references/upstream/doc/translations/README-pt-BR.md)
- [doc/translations/README-rs-RS.md](../references/upstream/doc/translations/README-rs-RS.md)
- [doc/translations/README-ru-RU.md](../references/upstream/doc/translations/README-ru-RU.md)
- [doc/translations/README-sk-SK.md](../references/upstream/doc/translations/README-sk-SK.md)
- [doc/translations/README-tr-TR.md](../references/upstream/doc/translations/README-tr-TR.md)
- [doc/translations/README-uk-UA.md](../references/upstream/doc/translations/README-uk-UA.md)
- [doc/translations/README-vi-VN.md](../references/upstream/doc/translations/README-vi-VN.md)
- [doc/translations/README-zh-CN.md](../references/upstream/doc/translations/README-zh-CN.md)
- [extra/boundarycheck/README.md](../references/upstream/extra/boundarycheck/README.md)
- [extra/cloak/README.txt](../references/upstream/extra/cloak/README.txt)
- [extra/dbgtool/README.txt](../references/upstream/extra/dbgtool/README.txt)
- [extra/dbwire/README.md](../references/upstream/extra/dbwire/README.md)
- [extra/esperanto/README.md](../references/upstream/extra/esperanto/README.md)
- [extra/esperanto/__main__.py](../references/upstream/extra/esperanto/__main__.py)
- [extra/icmpsh/README.txt](../references/upstream/extra/icmpsh/README.txt)
- [extra/runcmd/README.txt](../references/upstream/extra/runcmd/README.txt)
- [extra/runcmd/src/README.txt](../references/upstream/extra/runcmd/src/README.txt)
- [extra/shellcodeexec/README.txt](../references/upstream/extra/shellcodeexec/README.txt)
- [sqlmap.py](../references/upstream/sqlmap.py)
- [sqlmapapi.py](../references/upstream/sqlmapapi.py)
- [sqlmapapi.yaml](../references/upstream/sqlmapapi.yaml)
- [thirdparty/identywaf/LICENSE](../references/upstream/thirdparty/identywaf/LICENSE)
- [thirdparty/socks/LICENSE](../references/upstream/thirdparty/socks/LICENSE)

## 完整性与边界

源码 ZIP 是本项目完整仓库快照；未展开的源码、字典、规则、测试样本仍在其中。外部网站、子模块、Git LFS 实体与发行版二进制不等同于本仓库快照，入口及指针已原样保留。此包未安装或执行上游工具。
