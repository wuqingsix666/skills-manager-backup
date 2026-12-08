# Sliver：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| GetVersion(commonpb.Empty) → clientpb.Version | 服务器版本 | 只映射真实 RPC，不连接服务 | [源码](evidence/protobuf/rpcpb/services.proto) |
| GetOperators(commonpb.Empty) → clientpb.Operators | 操作员清单 | 管理信息读取，按已有服务授权 | [源码](evidence/protobuf/rpcpb/services.proto) |
| GetSessions(commonpb.Empty) → clientpb.Sessions | 会话状态清单 | 不启动会话或下发终端任务 | [源码](evidence/protobuf/rpcpb/services.proto) |
| GetBeacons(commonpb.Empty) → clientpb.Beacons | beacon 清单 | 状态不代表异步任务执行完成 | [源码](evidence/protobuf/rpcpb/services.proto) |
| GetJobs(commonpb.Empty) → clientpb.Jobs | 服务端任务/监听清单 | GetJobs 与 RestartJobs 副作用不同 | [源码](evidence/protobuf/rpcpb/services.proto) |
| Events(commonpb.Empty) → stream clientpb.Event | 事件订阅 | 流式结果需保留时间与事件类型 | [源码](evidence/protobuf/rpcpb/services.proto) |
| client/command 与 protobuf/*pb | CLI/RPC/message 定义 | 从固定归档继续检索，不能用旧命令手册猜现代 CLI | [源码](evidence/README.md) |

## 本地示例

只读固定 RPC 定义：
```sh
python scripts/read_upstream.py read protobuf/rpcpb/services.proto --max-chars 20000
```
本地归档检索保留所有方法名与类型，不连接 operator/server，也不生成或部署 implant。

## 固定源码定位

### protobuf/rpcpb/services.proto

- [L12](evidence/protobuf/rpcpb/services.proto#L12) / [上游 L12](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L12)：`rpc GetVersion(commonpb.Empty) returns (clientpb.Version);`
- [L18](evidence/protobuf/rpcpb/services.proto#L18) / [上游 L18](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L18)：`rpc GetOperators(commonpb.Empty) returns (clientpb.Operators);`
- [L26](evidence/protobuf/rpcpb/services.proto#L26) / [上游 L26](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L26)：`rpc GetSessions(commonpb.Empty) returns (clientpb.Sessions);`
- [L54](evidence/protobuf/rpcpb/services.proto#L54) / [上游 L54](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L54)：`rpc GetBeacons(commonpb.Empty) returns (clientpb.Beacons);`
- [L64](evidence/protobuf/rpcpb/services.proto#L64) / [上游 L64](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L64)：`rpc GetJobs(commonpb.Empty) returns (clientpb.Jobs);`
- [L66](evidence/protobuf/rpcpb/services.proto#L66) / [上游 L66](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L66)：`rpc RestartJobs(clientpb.RestartJobReq) returns (commonpb.Empty);`
- [L315](evidence/protobuf/rpcpb/services.proto#L315) / [上游 L315](https://github.com/BishopFox/sliver/blob/1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7/protobuf/rpcpb/services.proto#L315)：`rpc Events(commonpb.Empty) returns (stream clientpb.Event);`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
