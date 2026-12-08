# 上游离线知识库索引

来源：https://github.com/WerWolv/ImHex；固定提交：`34483cb90527cd71c92049ef3b1b2cc27936a1d4`。

完整源码档案：[source-34483cb90527.zip](../upstream/source-34483cb90527.zip)；共 1203 个文件。
已展开 56 个文档、技能、许可证或调用接口文件，均保留原始内容。

全部路径及映射见 [readable-files.json](../upstream/readable-files.json)，完整仓库文件列表见 [file-inventory.json](../upstream/file-inventory.json)。

## 快速入口

- [README.md](../references/upstream/README.md)
- [.github/PULL_REQUEST_TEMPLATE.md](../references/upstream/.github/PULL_REQUEST_TEMPLATE.md)
- [.github/scripts/delete-artifact.sh](../references/upstream/.github/scripts/delete-artifact.sh)
- [.gitmodules](../references/upstream/.gitmodules)
- [CMakeLists.txt](../references/upstream/CMakeLists.txt)
- [CMakePresets.json](../references/upstream/CMakePresets.json)
- [CODE_OF_CONDUCT.md](../references/upstream/CODE_OF_CONDUCT.md)
- [CONTRIBUTING.md](../references/upstream/CONTRIBUTING.md)
- [INSTALL.md](../references/upstream/INSTALL.md)
- [LICENSE](../references/upstream/LICENSE)
- [PLUGINS.md](../references/upstream/PLUGINS.md)
- [PRIVACY.md](../references/upstream/PRIVACY.md)
- [SECURITY.md](../references/upstream/SECURITY.md)
- [changelog.md](../references/upstream/changelog.md)
- [dist/AppImage/Dockerfile](../references/upstream/dist/AppImage/Dockerfile)
- [dist/Arch/Dockerfile](../references/upstream/dist/Arch/Dockerfile)
- [dist/compiling/docker.md](../references/upstream/dist/compiling/docker.md)
- [dist/compiling/linux.md](../references/upstream/dist/compiling/linux.md)
- [dist/compiling/macos.md](../references/upstream/dist/compiling/macos.md)
- [dist/compiling/windows.md](../references/upstream/dist/compiling/windows.md)
- [dist/msvc/Dockerfile](../references/upstream/dist/msvc/Dockerfile)
- [dist/web/Dockerfile](../references/upstream/dist/web/Dockerfile)
- [dist/web/compose.yml](../references/upstream/dist/web/compose.yml)
- [lib/libimhex/LICENSE](../references/upstream/lib/libimhex/LICENSE)
- [lib/third_party/imgui/imgui/LICENSE.txt](../references/upstream/lib/third_party/imgui/imgui/LICENSE.txt)
- [lib/third_party/imgui/imgui/README.md](../references/upstream/lib/third_party/imgui/imgui/README.md)
- [lib/third_party/imgui/imgui_test_engine/LICENSE.txt](../references/upstream/lib/third_party/imgui/imgui_test_engine/LICENSE.txt)
- [lib/third_party/imgui/imgui_test_engine/README.md](../references/upstream/lib/third_party/imgui/imgui_test_engine/README.md)
- [lib/third_party/imgui/imgui_test_engine/include/thirdparty/README.md](../references/upstream/lib/third_party/imgui/imgui_test_engine/include/thirdparty/README.md)
- [lib/third_party/imgui/imgui_test_engine/include/thirdparty/Str/README.md](../references/upstream/lib/third_party/imgui/imgui_test_engine/include/thirdparty/Str/README.md)
- [lib/third_party/imgui/imnodes/LICENSE.md](../references/upstream/lib/third_party/imgui/imnodes/LICENSE.md)
- [lib/third_party/imgui/imnodes/README.md](../references/upstream/lib/third_party/imgui/imnodes/README.md)
- [lib/third_party/imgui/implot/LICENSE.txt](../references/upstream/lib/third_party/imgui/implot/LICENSE.txt)
- [lib/third_party/imgui/implot/README.md](../references/upstream/lib/third_party/imgui/implot/README.md)
- [lib/third_party/imgui/implot3d/LICENSE](../references/upstream/lib/third_party/imgui/implot3d/LICENSE)
- [lib/third_party/imgui/implot3d/README.md](../references/upstream/lib/third_party/imgui/implot3d/README.md)
- [lib/third_party/llvm-demangle/LICENSE.TXT](../references/upstream/lib/third_party/llvm-demangle/LICENSE.TXT)
- [lib/third_party/llvm-demangle/include/llvm/Demangle/README.txt](../references/upstream/lib/third_party/llvm-demangle/include/llvm/Demangle/README.txt)
- [lib/third_party/microtar/LICENSE](../references/upstream/lib/third_party/microtar/LICENSE)
- [lib/third_party/microtar/README.md](../references/upstream/lib/third_party/microtar/README.md)
- [lib/third_party/miniaudio/LICENSE](../references/upstream/lib/third_party/miniaudio/LICENSE)
- [lib/third_party/nlohmann_json/LICENSE.MIT](../references/upstream/lib/third_party/nlohmann_json/LICENSE.MIT)
- [plugins/builtin/romfs/licenses/LICENSE](../references/upstream/plugins/builtin/romfs/licenses/LICENSE)
- [plugins/builtin/romfs/mcp/tools/execute_pattern_code.json](../references/upstream/plugins/builtin/romfs/mcp/tools/execute_pattern_code.json)
- [plugins/builtin/romfs/mcp/tools/get_pattern_console_content.json](../references/upstream/plugins/builtin/romfs/mcp/tools/get_pattern_console_content.json)
- [plugins/builtin/romfs/mcp/tools/get_patterns.json](../references/upstream/plugins/builtin/romfs/mcp/tools/get_patterns.json)
- [plugins/builtin/romfs/mcp/tools/list_open_data_sources.json](../references/upstream/plugins/builtin/romfs/mcp/tools/list_open_data_sources.json)
- [plugins/builtin/romfs/mcp/tools/open_file.json](../references/upstream/plugins/builtin/romfs/mcp/tools/open_file.json)
- [plugins/builtin/romfs/mcp/tools/read_data.json](../references/upstream/plugins/builtin/romfs/mcp/tools/read_data.json)
- [plugins/builtin/romfs/mcp/tools/select_data_source.json](../references/upstream/plugins/builtin/romfs/mcp/tools/select_data_source.json)
- [plugins/fonts/LICENSE](../references/upstream/plugins/fonts/LICENSE)
- [plugins/remote/LICENSE](../references/upstream/plugins/remote/LICENSE)
- [plugins/ui/LICENSE](../references/upstream/plugins/ui/LICENSE)
- [plugins/ui/source/ui/text_editor/LICENSE.txt](../references/upstream/plugins/ui/source/ui/text_editor/LICENSE.txt)
- [resources/dist/windows/LICENSE.rtf](../references/upstream/resources/dist/windows/LICENSE.rtf)
- [resources/dist/windows/wix/LicenseAgreementDlg.wxs](../references/upstream/resources/dist/windows/wix/LicenseAgreementDlg.wxs)

## 完整性与边界

源码 ZIP 是本项目完整仓库快照；未展开的源码、字典、规则、测试样本仍在其中。外部网站、子模块、Git LFS 实体与发行版二进制不等同于本仓库快照，入口及指针已原样保留。此包未安装或执行上游工具。
