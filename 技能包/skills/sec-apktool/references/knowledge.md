# Apktool 知识与判断规则

## 核心概念

- 资源 ID 与 framework 版本紧密相关，缺失符号不应靠随机替换资源值解决。
- Smali 是 Dalvik 字节码表达，不是 Java 源码。
- decode/build 的 -f 含义要按子命令区分，decode -f 会删除目标目录。
- 只解码 Manifest、跳过资源、跳过源码是不同模式，输出完整性必须标注。

## 决策规则

- 静态审查优先 decode 到新目录，明确列出被跳过的内容。
- 资源异常先查 framework 与工具分支；不要直接把 keep-broken-res 的结果当成可重建。
- build、签名、安装是不同环节，只在任务包括时继续。

## 本地上游地图

- [README.md](https://github.com/iBotPeaches/Apktool/blob/0a1c54f7db7a5591ff56b202d522bff79225cb36/README.md)
- [brut.apktool/apktool-cli/src/main/java/brut/apktool/Main.java](https://github.com/iBotPeaches/Apktool/blob/0a1c54f7db7a5591ff56b202d522bff79225cb36/brut.apktool/apktool-cli/src/main/java/brut/apktool/Main.java)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件可通过本技能 [read_upstream.py](../scripts/read_upstream.py)，按项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 白名单从原 E 盘固定归档读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

