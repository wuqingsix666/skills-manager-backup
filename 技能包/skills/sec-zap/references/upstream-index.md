# 上游离线知识库索引

来源：https://github.com/zaproxy/zaproxy；固定提交：`38ffe34a1b03fd3241e0bb233c2a083df875ee33`。

完整源码档案：[source-38ffe34a1b03.zip](../upstream/source-38ffe34a1b03.zip)；共 2267 个文件。
已展开 44 个文档、技能、许可证或调用接口文件，均保留原始内容。

全部路径及映射见 [readable-files.json](../upstream/readable-files.json)，完整仓库文件列表见 [file-inventory.json](../upstream/file-inventory.json)。

## 快速入口

- [README.md](../references/upstream/README.md)
- [BUILDING.md](../references/upstream/BUILDING.md)
- [CLA.md](../references/upstream/CLA.md)
- [CONTRIBUTING.md](../references/upstream/CONTRIBUTING.md)
- [LEGALNOTICE.md](../references/upstream/LEGALNOTICE.md)
- [LICENSE](../references/upstream/LICENSE)
- [RELEASING.md](../references/upstream/RELEASING.md)
- [SECURITY.md](../references/upstream/SECURITY.md)
- [docker/CHANGELOG.md](../references/upstream/docker/CHANGELOG.md)
- [docker/chrome/Dockerfile](../references/upstream/docker/chrome/Dockerfile)
- [docker/chrome/README.md](../references/upstream/docker/chrome/README.md)
- [docker/integration_tests/configs/scripts/af_context_tests.js](../references/upstream/docker/integration_tests/configs/scripts/af_context_tests.js)
- [docker/integration_tests/configs/scripts/session/session-mgmt-script.js](../references/upstream/docker/integration_tests/configs/scripts/session/session-mgmt-script.js)
- [docker/integration_tests/configs/scripts/standalone/af-diags.js](../references/upstream/docker/integration_tests/configs/scripts/standalone/af-diags.js)
- [docker/requirements.txt](../references/upstream/docker/requirements.txt)
- [docker/tests/README.md](../references/upstream/docker/tests/README.md)
- [docs/Kb.md](../references/upstream/docs/Kb.md)
- [docs/scanners.md](../references/upstream/docs/scanners.md)
- [gradle/spotless/license.java](../references/upstream/gradle/spotless/license.java)
- [python/scripts/generic-pytest/conftest.py](../references/upstream/python/scripts/generic-pytest/conftest.py)
- [python/scripts/generic-pytest/test_zap.py](../references/upstream/python/scripts/generic-pytest/test_zap.py)
- [python/scripts/watcher/report-v1.4.0.1.html](../references/upstream/python/scripts/watcher/report-v1.4.0.1.html)
- [python/scripts/watcher/watcher.py](../references/upstream/python/scripts/watcher/watcher.py)
- [python/scripts/wavsep/report-trunk.html](../references/upstream/python/scripts/wavsep/report-trunk.html)
- [python/scripts/wavsep/report-v1.4.0.1.html](../references/upstream/python/scripts/wavsep/report-v1.4.0.1.html)
- [python/scripts/wavsep/report-v2.0.0-high.html](../references/upstream/python/scripts/wavsep/report-v2.0.0-high.html)
- [python/scripts/wavsep/report-v2.0.0-insane.html](../references/upstream/python/scripts/wavsep/report-v2.0.0-insane.html)
- [python/scripts/wavsep/report-v2.0.0-low.html](../references/upstream/python/scripts/wavsep/report-v2.0.0-low.html)
- [python/scripts/wavsep/report-v2.0.0-medium.html](../references/upstream/python/scripts/wavsep/report-v2.0.0-medium.html)
- [python/scripts/wavsep/report-v2.2.1-high.html](../references/upstream/python/scripts/wavsep/report-v2.2.1-high.html)
- [python/scripts/wavsep/report-v2.2.1-insane.html](../references/upstream/python/scripts/wavsep/report-v2.2.1-insane.html)
- [python/scripts/wavsep/report-v2.2.1-low.html](../references/upstream/python/scripts/wavsep/report-v2.2.1-low.html)
- [python/scripts/wavsep/report-v2.2.1-medium.html](../references/upstream/python/scripts/wavsep/report-v2.2.1-medium.html)
- [python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-H-M.html](../references/upstream/python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-H-M.html)
- [python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-I-M.html](../references/upstream/python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-I-M.html)
- [python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-M-M.html](../references/upstream/python/scripts/wavsep/wavsep-1.5-ZAP-weekly-RB-M-M.html)
- [python/scripts/wavsep/wavsep.py](../references/upstream/python/scripts/wavsep/wavsep.py)
- [snap/README.md](../references/upstream/snap/README.md)
- [zap/src/main/dist/README](../references/upstream/zap/src/main/dist/README)
- [zap/src/main/dist/README.weekly](../references/upstream/zap/src/main/dist/README.weekly)
- [zap/src/main/dist/license/COPYING](../references/upstream/zap/src/main/dist/license/COPYING)
- [zap/src/main/dist/plugin/Readme.txt](../references/upstream/zap/src/main/dist/plugin/Readme.txt)
- [zap/src/main/resources/resource/readme.txt](../references/upstream/zap/src/main/resources/resource/readme.txt)
- [zap/src/main/resources/resource/readme_zap_logo.txt](../references/upstream/zap/src/main/resources/resource/readme_zap_logo.txt)

## 完整性与边界

源码 ZIP 是本项目完整仓库快照；未展开的源码、字典、规则、测试样本仍在其中。外部网站、子模块、Git LFS 实体与发行版二进制不等同于本仓库快照，入口及指针已原样保留。此包未安装或执行上游工具。
