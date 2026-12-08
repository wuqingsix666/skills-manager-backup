# ffuf：知识与判断

## 1. FUZZ 是默认替换点，-w path:KEY 可定义关键字

FUZZ 是默认替换点，-w path:KEY 可定义关键字；请求中没有对应关键字会产生错误或无效测试。

## 2. clusterbomb 为组合积，pitchfork 对应位置组合，sniper 逐位置

clusterbomb 为组合积，pitchfork 对应位置组合，sniper 逐位置；候选规模应先计算。

## 3. matcher 接纳响应，filter 排除响应

matcher 接纳响应，filter 排除响应；状态匹配与响应大小过滤不能互相替代。

## 4. 软 404 常返回 200

软 404 常返回 200；长度随 token/时间变化时单一 -fs 过滤不稳定。

## 5. 自动校准 -ac/-ach 有自己的假设

自动校准 -ac/-ach 有自己的假设；报告要保留启用情况和过滤规则。

## 6. -maxtime 与 -maxtime-job 控制不同层级

-maxtime 与 -maxtime-job 控制不同层级；递归深度、并发和速率分别影响总量/瞬时负载。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
