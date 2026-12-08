# ImHex 原始工具调用

本文件针对固定提交 `34483cb90527cd71c92049ef3b1b2cc27936a1d4`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## GUI 接口
主要读取路径是 Hex Editor、Pattern Editor/Pattern Data、Find、Data Information、Diffing、Bookmarks、Data Processor。具体菜单以安装版本可见界面为准，README 的截图与 Features 是本快照证据。

## 本地只读示例
打开一份授权文件副本，选中已知偏移，记录长度、原始 hex 和解码方式；在 Pattern Editor 加载已审阅的格式解析器，核对字段高亮是否对应相同字节。读取结果不保存回输入文件。对照两份副本时用 Diffing 查看结构和偏移差异。

## 扩展调用
插件通过 libimhex 与 ImHex API/Content Registry 交互；README 的 Plugin development 指向 SDK 与模板。PatternLanguage、ImHex-Patterns 是独立上游，按归档 provenance 判定是否包含。没有核实参数前不要写 `imhex --scan`、`--decompile`、`--mcp` 等自造 CLI。

## 证据
README.md:62 起 Features；93–139：pattern 与数据显示变换；283–322：content updater/Pattern Language/数据库外链；379–392：插件 SDK；429–432：libimhex 与 UI 插件库的组件边界。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

