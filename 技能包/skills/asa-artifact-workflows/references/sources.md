# 原创范围与公开来源

本技能的路由表、CSV 教学 schema、检查程序与测试为本次独立知识库原创。只参考以下公开源的工作方法，没有复制本机 custom/plugin 正文或上游脚本；没有宣称官方技能已经安装。

固定研究版本：openai/skills main 49f948faa9258a0c61caceaf225e179651397431。该版本 README 已声明仓库弃用并转向 openai/plugins，不把它称为当前所有插件的实现或本机版本。

| 方法参考 | 固定来源 | 许可 |
| --- | --- | --- |
| PDF 的文本检查与页渲染分别验收 | [pdf/SKILL.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf/SKILL.md) | 同目录 LICENSE.txt 原文 Apache-2.0 |
| notebook 文件生成与从头执行分别验收 | [jupyter-notebook/SKILL.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/jupyter-notebook/SKILL.md) | 同目录 LICENSE.txt 原文 Apache-2.0 |
| 语音生成需要实际环境与音频验证 | [speech/SKILL.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/speech/SKILL.md) | 同目录 LICENSE.txt 原文 Apache-2.0 |
| 转录的实际调用与转录结果核验 | [transcribe/SKILL.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/transcribe/SKILL.md) | 同目录 LICENSE.txt 原文 Apache-2.0 |

固定原文及完整许可保存在 research/general-skills-20261013/openai--skills/upstream/skills/.curated/ 对应目录；每份大小、Git blob SHA 与 SHA256 见同研究根的 source-manifest.json。

新公开导航是 [openai/plugins](https://github.com/openai/plugins/tree/0722921d5542fc593105c27bd52630babd8b8c2a)，固定 0722921d5542fc593105c27bd52630babd8b8c2a。仓库级 license API hint 为空不能作为整库复制许可；各 skill 的实际许可须单独查验。没有本任务需要的可核验许可/正文时，仅记录导航，不复制。
