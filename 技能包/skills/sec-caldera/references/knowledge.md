# CALDERA：知识与判断

## 1. ability 是具体执行能力，adversary 组合能力

ability 是具体执行能力，adversary 组合能力；ATT&CK ID 标注不保证实现覆盖该技术全部行为。

## 2. operation 是具体演练实例，link 是具体执行链项

operation 是具体演练实例，link 是具体执行链项；计划包含某能力不等于链项执行成功。

## 3. facts 与 relationships 由来源、parser 或操作产生

facts 与 relationships 由来源、parser 或操作产生；自动规划依赖它们的正确性与范围。

## 4. executor/platform 决定命令环境

executor/platform 决定命令环境；同能力在 Windows/Linux 或不同 shell 下结果可能不同。

## 5. cleanup 定义与执行证据都要记录，报告不能因配置存在 cleanup 就声称已恢复

cleanup 定义与执行证据都要记录，报告不能因配置存在 cleanup 就声称已恢复。

## 6. REST GET 通常为对象读取，POST report 虽为 POST 也可能是生成报告

REST GET 通常为对象读取，POST report 虽为 POST 也可能是生成报告；具体路由/handler 决定副作用。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
