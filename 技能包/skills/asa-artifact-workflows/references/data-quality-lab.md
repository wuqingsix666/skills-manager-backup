# 离线 CSV 数据质量练习

本练习只使用 Python 标准库和自制数据，不访问网络，也不生成 XLSX、DOCX、PPTX、PDF、图片或音视频。

教学表结构固定为 record_id、label、amount、unit；amount 是非负普通十进制、最多两位小数，unit 必须明确是“元”。这些限制只适用于本练习，不是所有业务数据的通用规则。科学计数法、千位分隔符或分/美元金额应由实际业务先定义解析与换算，不在这里默默处理。

检查空 ID/标题/金额/单位、重复 ID、非法/非有限/负金额、超过两位小数、非矩形行、重复/缺失/未知表头。重复 ID 的所有成员都被排除，避免随意选择一行。疑似 spreadsheet 公式的文本标为提醒，展示到 HTML 时转义；不执行公式。

报告中的 valid_subtotal 只求没有 error 的记录，errors 存在时 complete=false。它不能被冒充全表总金额。脚本保留原输入，只报告问题；不会自动补零、删除或改单位。所有数值用 Decimal 累加，避免二进制浮点误差。

从技能根执行：

```powershell
python -B scripts/csv_quality_lab.py demo --output-parent E:/AI-Workspace/Projects/DSH-Skills-Lab/research/general-skills-20261013/artifact-lab
python -B scripts/test_csv_quality_lab.py
python -B scripts/csv_quality_lab.py check --csv path/to/data.csv
```

demo 每次创建一个新的 demo-* 目录，写入合成 input.csv、quality-report.json 和 quality-report.html，不覆盖旧演示。check 只读不超过 1 MiB 的 UTF-8 CSV，输出 JSON；有 error 时退出码 2。真实数据不要混入知识库演示目录。

验收案例：将混合单位与重复 ID 的价格表请求汇总成“可继续计算的表格”。先给出缺口报告和有效记录小计；取得真实字段约定并解决问题后，再交用户指定的原生表格。只有 CSV/HTML 实验通过时，应记录“数据前处理练习通过，原生表格与视觉验收尚未执行”。
