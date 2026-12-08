# 固定来源练习

本轮来源收录使用项目 `scripts/fetch_general_sources.py` 的 inspect/fetch 两阶段：先固定公开分支观察到的 commit 和 tree，再由人工审阅的 selection.json 选择文件。下载时核对 Git blob、大小、SHA256，拒绝非普通 blob 与过大选择，不运行上游文件。

在项目根执行本技能的只读核验，例如：

```powershell
& '<自己的Python绝对路径>' -B 'skills/asa-source-research/scripts/check_source_manifest.py' 'research/general-skills-20261013/openai--plugins/source-manifest.json' --root '.'
```

`passed=true` 只说明来源清单与这些文件字节/固定URL一致。它没有验证平台运行环境、仓库整体真实性、全部技能行为或许可证适用范围；Git/SHA 是完整性证据，不是数字签名或漏洞结论。

合成验收：正常原文、同尺寸改动、只重写SHA256但Git blob未更新、branch替代commit、URL另指commit、缺少许可、逐路径许可、越界路径和重复成员。运行 `scripts/test_source_manifest.py`；测试只创建 E 盘项目 research 中自己的临时文件，清理只处理这些生成的 fixture。

收录记录至少留：为什么选它、在哪个任务用、依赖是否就绪、选定文件版本、许可原文、实际检查/结果、未接入部分。不能把热门项目 README 的评分或胜率写成本库实测。
