# mitmproxy：知识与判断

## 1. flow 包含协议对象和连接上下文，request/response 只是 HTTP flow 的一部分

flow 包含协议对象和连接上下文，request/response 只是 HTTP flow 的一部分；错误流也要保留。

## 2. regular、reverse、upstream、transparent 等 mode 改变连接路径与权限要求，不能只换端口互相替代

regular、reverse、upstream、transparent 等 mode 改变连接路径与权限要求，不能只换端口互相替代。

## 3. 读取 -r 文件与 -C 客户端回放不同

读取 -r 文件与 -C 客户端回放不同；回放可能重做支付/写入等业务动作。

## 4. -n 禁止启动代理服务，与只读 -r 组合适合本地流量审阅

-n 禁止启动代理服务，与只读 -r 组合适合本地流量审阅。

## 5. addon hooks 有明确生命周期

addon hooks 有明确生命周期；requestheaders 与 request、responseheaders 与 response 关注的 body 可用性不同。

## 6. CA 信任、上游证书验证和应用证书固定是不同层

CA 信任、上游证书验证和应用证书固定是不同层；抓不到明文不等于服务器 TLS 故障。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
