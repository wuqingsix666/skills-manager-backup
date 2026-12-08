# OWASP Amass：知识与判断

## 1. 资产发现输出包含关系而不只是域名列表

资产发现输出包含关系而不只是域名列表；同 ASN、证书或组织名称仅构成关联线索。

## 2. 当前 amass 是多个子命令的路由入口

当前 amass 是多个子命令的路由入口；独立 oam_enum/oam_subs 等与 collection engine 协作。

## 3. enum -rigid 禁止 scope expansion，应与业务范围共同审阅

enum -rigid 禁止 scope expansion，应与业务范围共同审阅。

## 4. enum -passive 在固定源码被标记 deprecated

enum -passive 在固定源码被标记 deprecated；旧教程中的显式 passive 选项不代表当前默认行为。

## 5. enum -active 会尝试 zone transfer 和证书名称抓取，-brute/-alts 引入名称生成

enum -active 会尝试 zone transfer 和证书名称抓取，-brute/-alts 引入名称生成；各项单独评估。

## 6. 变化跟踪应比较相同来源、时间窗口和配置

变化跟踪应比较相同来源、时间窗口和配置；采集失败不能直接称为资产下线。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
