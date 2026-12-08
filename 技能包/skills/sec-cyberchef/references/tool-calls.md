# CyberChef 原始工具调用

本文件针对固定提交 `609951ac13967da6d497e0600c922f56bfd0b7af`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 GUI
四个区域为 Input、Output、Operations、Recipe。通过搜索 operation、拖入 recipe、填写参数与 Bake/Auto Bake 执行；Breakpoints 支持逐步看中间数据，Save recipe 保存配置，Save to file 保存输出。

## 可复核的本地示例
输入合成文本 `SGVsbG8=`，选择 `From Base64`，保持标准字母表，Bake 后应得到 `Hello`。再用 `To Base64` 验证回转；报告具体 recipe 和参数。此例不触及目标系统或真实秘密。

## 开发/API 接口
README 列出 `npm start`、`npm run build`、`npm test`、`npm run testui`、`npm run lint` 与 `npm run newop`；这些是开发任务，不是通用数据处理 CLI。Node API 存在但方法签名须读相应 Wiki/源码，不能自造 `cyberchef --decrypt` 或默认 REST/MCP 服务。

## 证据
README.md:91–102 npm tasks；106–111 GUI 四区；128–152 断点、保存与客户端处理；155 起 deep linking；173 Node v24/v26。官方 Wiki 的 Node API 属外部文档，是否已收录以索引为准。

## 原始接口保全

本项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 引用原 E 盘固定源码归档，本技能 upstream 目录只保存来源与清单。需要原始参数时从 [upstream-index.md](upstream-index.md) 和本技能 [read_upstream.py](../scripts/read_upstream.py) 定位；入口调用共享 reader 并核对完整摘要及来源。源码单成员提取只允许项目 research/ 全新子目录、上限 16 MiB；这与上文实际工具的提取/运行参数不同，具体命令见 [SKILL.md](../SKILL.md)。子模块、LFS、外部文档与发行资产以历史 provenance 的覆盖说明为准。

