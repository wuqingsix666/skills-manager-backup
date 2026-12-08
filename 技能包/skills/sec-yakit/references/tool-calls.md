# Yakit：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| Version(Empty) → VersionResponse | 引擎版本查询 | 真实 RPC 名称来自 service Yak | [源码](evidence/app/protos/grpc.proto) |
| Echo(EchoRequest) → EchoResposne | 连接回显 | EchoResposne 拼写按上游原文保留 | [源码](evidence/app/protos/grpc.proto) |
| QueryHTTPFlows(QueryHTTPFlowRequest) → QueryHTTPFlowResponse | 分页/筛选 → 历史流量 | 具体筛选字段查 message 定义 | [源码](evidence/app/protos/grpc.proto) |
| GetHTTPFlowById / GetHTTPFlowByHash | ID/hash → HTTPFlow | 读取已有流量，不重发请求 | [源码](evidence/app/protos/grpc.proto) |
| GetHTTPFlowBodyById | 请求 ID → stream GetHTTPFlowBodyByIdResponse | 按流式消息重组 body | [源码](evidence/app/protos/grpc.proto) |
| MITM(stream MITMRequest) → stream MITMResponse | 双向流 → 劫持/代理事件 | 会启动代理与处理实时流量，单独授权范围 | [源码](evidence/app/protos/grpc.proto) |
| HTTPFuzzer(FuzzerRequest) → stream FuzzerResponse | 请求和 fuzz 参数 → 流式测试结果 | 会发真实请求，不能当离线解析接口 | [源码](evidence/app/protos/grpc.proto) |
| QueryHTTPFuzzerResponseByTaskId | task ID → 历史任务响应 | 优先分析已有任务 | [源码](evidence/app/protos/grpc.proto) |

## 本地示例

离线查看本包保留的完整协议定义：
```sh
python scripts/read_upstream.py read app/protos/grpc.proto --max-chars 24000
python scripts/read_upstream.py search "QueryHTTPFlows" --glob "*.proto" --limit 15
```
未连接 Yak 引擎、未安装证书，也未执行插件。

## 固定源码定位

### app/protos/grpc.proto

- [L124](evidence/app/protos/grpc.proto#L124) / [上游 L124](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L124)：`rpc Version(Empty) returns (VersionResponse);`
- [L128](evidence/app/protos/grpc.proto#L128) / [上游 L128](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L128)：`rpc Echo(EchoRequest) returns(EchoResposne);`
- [L137](evidence/app/protos/grpc.proto#L137) / [上游 L137](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L137)：`rpc MITM(stream MITMRequest) returns (stream MITMResponse);`
- [L216](evidence/app/protos/grpc.proto#L216) / [上游 L216](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L216)：`rpc GetHTTPFlowByHash(GetHTTPFlowByHashRequest) returns (HTTPFlow);`
- [L217](evidence/app/protos/grpc.proto#L217) / [上游 L217](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L217)：`rpc GetHTTPFlowById(GetHTTPFlowByIdRequest) returns (HTTPFlow);`
- [L218](evidence/app/protos/grpc.proto#L218) / [上游 L218](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L218)：`rpc GetHTTPFlowBodyById(GetHTTPFlowBodyByIdRequest) returns (stream GetHTTPFlowBodyByIdResponse);`
- [L219](evidence/app/protos/grpc.proto#L219) / [上游 L219](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L219)：`rpc GetHTTPFlowByIds(GetHTTPFlowByIdsRequest) returns (HTTPFlows);`
- [L220](evidence/app/protos/grpc.proto#L220) / [上游 L220](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L220)：`rpc QueryHTTPFlows(QueryHTTPFlowRequest) returns (QueryHTTPFlowResponse);`
- [L223](evidence/app/protos/grpc.proto#L223) / [上游 L223](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L223)：`rpc QueryHTTPFlowsIds(QueryHTTPFlowsIdsRequest) returns (QueryHTTPFlowsIdsResponse);`
- [L230](evidence/app/protos/grpc.proto#L230) / [上游 L230](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L230)：`rpc QueryHTTPFlowsProcessNames(QueryHTTPFlowRequest) returns (QueryHTTPFlowsProcessNamesResponse);`
- [L243](evidence/app/protos/grpc.proto#L243) / [上游 L243](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L243)：`rpc HTTPFuzzer(FuzzerRequest) returns (stream FuzzerResponse);`
- [L271](evidence/app/protos/grpc.proto#L271) / [上游 L271](https://github.com/yaklang/yakit/blob/3a9c86d34e15f9eed32ffa3dafd454a33cf48d11/app/protos/grpc.proto#L271)：`rpc QueryHTTPFuzzerResponseByTaskId(QueryHTTPFuzzerResponseByTaskIdRequest) returns (QueryHTTPFuzzerResponseByTaskIdResponse) ;`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
