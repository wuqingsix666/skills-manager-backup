# Nmap：知识与判断

## 1. open 表示有应用接受连接/数据，closed 表示可达但没有监听

open 表示有应用接受连接/数据，closed 表示可达但没有监听；filtered 反映探测被阻断或无法判定。

## 2. 主机发现策略和端口扫描策略独立

主机发现策略和端口扫描策略独立；发现阶段未响应不证明设备不存在。

## 3. TCP/UDP 与 IPv4/IPv6 的证据不能互相替代

TCP/UDP 与 IPv4/IPv6 的证据不能互相替代。

## 4. 服务名可能来自端口表或版本探测

服务名可能来自端口表或版本探测；必须记录 method/confidence 等字段，而不是直接认定软件版本。

## 5. XML 中 host、ports、extraports、script 与 runstats 有不同粒度

XML 中 host、ports、extraports、script 与 runstats 有不同粒度；保留 start/end 与 scaninfo 才能描述覆盖。

## 6. NSE 分类是作者标签

NSE 分类是作者标签；auth、intrusive、brute、exploit 等类别提示行为审阅重点，具体代码为准。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
