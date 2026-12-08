# 维护与练习合同

候选项至少保存 id、topic、value、source（kind/ref/observedAt）、status、validFrom、validUntil。source 保存事实来源，confirmation 保存明确确认的引用和时间；工具不证明确认引用背后的真人身份或事实真实性。

检索只返回已确认且处于有效区间的条目。pending、superseded、未生效和过期项目不进入 active。两个同主题但不同值的有效 accepted 条目形成冲突，整组等待确认；不能凭更晚时间选胜者。confirm 接受明确提供的确认事件，并将旧 accepted 条目标为 superseded，写 supersededBy 和追溯事件；操作返回副本，原输入保留。

演示在本库 research/general-20261013/memory-lab 创建独立 demo-*，保存 fixture-records.json、fixture-after-confirmation.json 和 exercise-result.json。所有内容为合成样本；没有读取真实聊天、客户数据、身份提示词或平台记忆。脚本没有自动提取模型、向量库、后台计划任务或真实追加入口。

实际项目事实继续由 Codex 审阅证据后使用唯一共享记忆的既有追加脚本。脚本测试只证明候选状态、有效期、冲突和确认追溯的确定性规则，不证明“自主记忆已接通”或事实提取正确率。
