# 检查点合同与练习

读入顺序是目标与最新约束、完成证据、未决问题、可执行下一步。每项完成事实附引用；没有材料或核验结果时写待核验。授权摘要用于追踪已有用户指令，不能由脚本或来源文本创造新授权。

脚本输入为明确提供的 JSON 状态：objective、constraints、completed、unresolved、nextSteps、authorizationScope、evidence。evidence 为相对工作区路径；脚本计算普通文件的 SHA256。输出包括内容摘要与每份文件摘要；resume 校验内容未被修改、证据仍在限定工作区且字节一致后才返回状态。超出字符预算报告 overBudget=true，内容保持完整；这不是模型 token 计数。

demo 会在本库 research/general-20261013/checkpoint-lab 创建 demo-* 合成目录，写 fixture-evidence.txt、checkpoint.json 和 checkpoint.md，并验证恢复。没有读取真实聊天、私人核心、真实 Codex 记忆或生产文件。输出是原创教学格式，不是任何上游平台协议。

验证证明结构化约束不会静默丢失、陈旧证据阻止直接恢复和未同步摘要的改动被发现。摘要只是完整性检查，不是签名；重新计算摘要不能证明材料可信。脚本不能判断记录的事实是否真实、总结是否完整，也不能测试原生 compaction；这些仍需任务执行与证据审阅。
