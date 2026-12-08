# ILSpy 原始工具调用

本文件针对固定提交 `df79031e93966c7615e7f15c0ef0496cb992aa49`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
ilspycmd --help
ilspycmd --version
ilspycmd -l c E:/samples/library.dll
ilspycmd -t Example.Service E:/samples/library.dll
ilspycmd -il E:/samples/library.dll
```
上述分析只读取本地程序集并打印结果，不运行目标程序集。项目导出 `ilspycmd -p -o E:/analysis/ilspy-project E:/samples/library.dll` 会创建目录。

## 原始接口要点
- `-o|--outputdir` 默认无则写 stdout；`-p|--project` 需要 -o。
- `-m|--member` 接受 XML documentation ID 或 metadata token；`-t|--type` 指完全限定类型名。
- `--list-resources`、`--resource <name>`、`--dump-table <table>`、`--dump-pdb`。
- `--json` 仅配合 --dump-table 或 --dump-pdb。
- GUI、PowerShell cmdlets 与 ICSharpCode.Decompiler NuGet API 都是真实前端，签名应读对应源码，不给 GUI 伪造扫描命令。

## 证据
README.md:3、9–18：跨平台 UI 与各前端；48–74：SDK/子模块要求。
ICSharpCode.ILSpyCmd/README.md:17–60 参数和 JSON 限制，98–125 示例。完整帮助输出保存在该原文中。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

