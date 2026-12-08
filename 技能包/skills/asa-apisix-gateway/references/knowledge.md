# APISIX：路由、鉴权与限流知识库

资料核对日期：2026-10-11。本库为官方资料的原创学习笔记，不是发行包或完整手册。动态文档此次显示 APISIX 3.19.0；实际配置应切换到安装版本的文档。

## 请求经过哪些对象

Route 负责匹配 URI、Host、方法等条件，并挂接插件和转发目标。Upstream 描述节点和负载均衡。Consumer 表示调用者身份；Service 可以复用上游与插件配置。入门时先把一个路由连到一个回显上游，再观察插件逐项改变请求结果。[路由官方说明](https://apisix.apache.org/docs/apisix/getting-started/configure-routes/)

代理端口接收业务请求；Admin API 修改网关配置，两者凭据与权限不同。实验中管理入口只应在本地或隔离管理网络可达。容器内的 127.0.0.1 指向容器自身，不能直接当成宿主机或另一个容器的地址。

## 鉴权的两个起点

- **key-auth**：给 Consumer 配置专用测试凭据，在 Route 上启用插件。缺少或错误凭据应被网关拒绝；有效凭据再进入上游。`hide_credentials` 用于减少向上游传递凭据；请求日志仍需单独脱敏。优先用请求头传 Key，避免把 Key 放进 URL。[官方文档](https://apisix.apache.org/docs/apisix/plugins/key-auth/)
- **jwt-auth**：学习“签发方生成 Token → 网关验签与检查有效性 → 关联 Consumer”。明确密钥标识、算法、有效期及业务要求；把伪造签名、过期 Token 与真实有效 Token 分别测试。`key_claim_name` 的默认密钥标识字段为 `key`；`claims_to_verify` 检查存在的时间声明，不等于强制 Token 必须含 `exp`。需要强制有效期时另行落实发行与验证规则。Token 的内容可解码不表示可信；通过身份验证也不表示具备任意业务权限。[官方文档](https://apisix.apache.org/docs/apisix/plugins/jwt-auth/)

## 限流如何选择

`limit-count` 控制时间窗内次数，`limit-req` 适合学习速率与突发流量控制。限流 Key 决定谁共享计数：按 IP 可能让同 NAT 的用户互相影响；按已认证 Consumer 更接近调用者配额。不要把客户端任意传来的身份头直接当可信计费维度。[limit-count](https://apisix.apache.org/docs/apisix/plugins/limit-count/)、[limit-req](https://apisix.apache.org/docs/apisix/plugins/limit-req/)

`policy: local` 的计数位于当前实例内存。跨节点共同计数需要合适的共享后端与相同配置；还要验证后端故障时是拒绝请求还是降级放行。窗口计数会受到边界与并发影响，不能替代付费订单或精确权益账本。实验建议显式设置 `rejected_code: 429`，避免把默认响应误读为上游故障。

## 源码阅读路径

先在对应 release tag 中阅读，下面的 master 链接用于定位文件：

1. [key-auth.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/key-auth.lua)：找配置 schema、请求凭据提取、Consumer 关联、拒绝响应与凭据隐藏逻辑。
2. [jwt-auth.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/jwt-auth.lua)：沿 Token 提取、验签与 Consumer 查找阅读，不仅看 Token 解码函数。
3. [limit-count.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/limit-count.lua)：追踪计数 Key、存储策略、阈值判断和响应头；文件若已重构，沿其 require 继续查同 tag 的实现。
4. 对照仓库内同插件的测试用例，记录哪些情况被拒绝、哪些进入上游。读到测试不等于已在自己的环境通过测试。

## 排障观察表

| 现象 | 优先核对 | 可观察证据 |
| --- | --- | --- |
| 未命中路由 | URI、Host、方法与优先级 | 网关路由日志、实际请求字段 |
| 有 Key 仍失败 | 凭据位置、Consumer 与配置是否生效 | 脱敏响应、配置版本 |
| 每个节点都能多放行 | 是否使用 local、Key 是否一致 | 逐节点请求结果与共享计数 |
| 网关放行而业务拒绝 | 身份与业务权限、上游路径 | 上游日志、请求 ID |

成功标准是能解释并复现实验结果，不是只收到一次 200。
