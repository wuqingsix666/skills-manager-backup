# CSV 内容验收实验

使用本批 [合成素材](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/planning-verification-fixtures/input-inspection.json)：三个虚构订单，`order_id` 唯一，金额按精确数值比较，状态按文本比较。

`export-receipt.json` 只记录生成进程 exit 0；`actual-bad.csv` 把一行金额与状态写错。应该比较期望与实际文件，保留坏结果，再用 `actual-correct.csv` 检查正确、乱序且金额表示略有变化的结果可以通过。

在本技能目录，使用实际可用 Python 3 解释器：

```text
python -B scripts/compare_csv_records.py <expected.csv> <actual.csv> --key order_id --numeric-field amount
python -B -m unittest discover -s scripts -p test_compare_csv_records.py -v
```

CLI 成功匹配 exit 0，有效输入但不符 exit 1，非法格式/读取错误 exit 2。检查器不运行生成器，不写文件，不联网。只读取显式两个 CSV，上限各 8 MiB/50000 行；UTF-8 和 BOM、CSV 引号、行/列乱序均支持。

字段集合须一致，唯一 key 按原文本关联记录；默认字段值精确文本比较。明确列入 `--numeric-field` 的字段使用 Decimal 精确值比较，不用浮点近似；未指定数值字段时 59 与 59.00 是不同文本。数值 key 不支持，缺 key/数值列、重复/空 key、坏数字、NaN、无穷、重复列和不齐行拒绝。不额外判断这些要求是否适合某个真实数据合同。

输出绑定本次实际读取的 `expected_sha256`、`actual_sha256`，列出缺失、多余与不符的 key/字段。它避免顺带输出完整行值，但 key 仍可能属于真实数据；本批只使用合成材料。变更 actual 的任一字节会改变摘要；对同一产物的内容变化重新比较，而不沿用旧 PASS。

14 个行为测试覆盖错误输出、金额微小差异、状态、行集、字段合同、身份唯一性、非有限数值、编码/边界和摘要变化。这些测试只验证此工具；真实任务仍需独立确定期望输入正确、覆盖条件完整，并选择相应领域检查。

可保存一条简明验收记录：要求 ID、输入/产物标识、实际命令或观察、预期、实际、支持结论、未覆盖范围。对截图/文档采用实际渲染检查，对 API 采用真实响应和状态检查，对构建采用对应构建回执，不一律转换成 CSV。
