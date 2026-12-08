# Yakit：知识与判断

## 1. GUI 操作是对引擎 RPC 的封装，排障先判断客户端显示、通信协议还是引擎执行层的问题

GUI 操作是对引擎 RPC 的封装，排障先判断客户端显示、通信协议还是引擎执行层的问题。

## 2. MITM 是双向流式 RPC，HTTPFuzzer 是服务端流式结果

MITM 是双向流式 RPC，HTTPFuzzer 是服务端流式结果；不能用单个 JSON 请求冒充完整流协议。

## 3. HTTP 原文可能被修复 CRLF、Content-Length、chunk/boundary

HTTP 原文可能被修复 CRLF、Content-Length、chunk/boundary；显示请求与实际发包应分别确认。

## 4. Fuzztag 可产生组合积和脚本热加载

Fuzztag 可产生组合积和脚本热加载；静态看标签数不能估计最终请求量。

## 5. 历史 HTTPFlow 与 Fuzzer 任务结果有不同索引

历史 HTTPFlow 与 Fuzzer 任务结果有不同索引；以 ID/hash/任务 ID 关联，不只靠 URL。

## 6. proto 内 Query 与 Get 类接口也可能触及敏感历史

proto 内 Query 与 Get 类接口也可能触及敏感历史；只取必要字段，输出中去除 cookie/token 和个人信息。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
