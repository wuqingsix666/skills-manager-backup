# wshobson Agents：核验接口与调用边界

所有上游程序示例均为接口记录，未在打包时安装或执行。只有自带只读 ZIP helper 是本包装实际验证的离线入口。上游工具运行依当前任务授权与依赖环境。

README.md:60-65 给出 Codex native marketplace 接口，:76-83 给出单技能分发接口，:97-106 给出 adapter 安装目标。以下是文档核验的形式，执行会改变客户端配置，不能因读本 Skill 自动运行：
```text
codex plugin marketplace add wshobson/agents
codex plugin add python-development@claude-code-workflows
gh skill install wshobson/agents python-testing-patterns
npx skills add wshobson/agents --skill python-testing-patterns
```
上述 Python 例子是上游原例，非安全推荐；安全组件按 manifest 确认真名。
离线接口：
```sh
python scripts/read_upstream.py list --glob 'plugins/reverse-engineering/*' --limit 80
python scripts/read_upstream.py read docs/harnesses.md --max-chars 24000
python scripts/read_upstream.py search 'security-sast' --glob '*.md' --limit 15
```
`make install-opencode/install-antigravity/install-copilot/install-pi` 是安装 adapter，不是安全扫描器。保留原始 interfaces，不把 slash Command 直接转换为 shell。

## 原始知识与归档读取

完整固定提交源码存于 `upstream/source-*.zip`，可直接展开检查；可读资料整理于 `references/upstream/`。先读 [上游文件索引](upstream-index.md) 和 [来源与校验信息](../upstream/provenance.json)。外部链接、Git 子模块与下载的发布二进制若不在归档清单中，只有指针，不能声称已经镜像。

在本技能目录执行以下自带读取助手；它只读取/搜索 ZIP，不运行上游代码：
```sh
python scripts/read_upstream.py list --glob '*.md' --limit 100
python scripts/read_upstream.py read README.md --max-chars 30000
python scripts/read_upstream.py search 'MCP' --glob '*.md' --limit 30
```
`extract PATH --out NEW_OUTPUT_PATH` 只导出选定文件且拒绝覆盖；请先 list 确认真正存在的路径。read 的字符上限和 search 的 8MB 单文件上限意味着输出可被截断，大文件完整内容仍在归档中。
