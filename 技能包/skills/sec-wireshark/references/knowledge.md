# Wireshark：知识与判断

## 1. capture filter 是 BPF 风格并在采集前筛包，display filter 在解析后按协议字段筛选

capture filter 是 BPF 风格并在采集前筛包，display filter 在解析后按协议字段筛选；两种语法不互换。

## 2. PCAPNG 可保存多个接口和额外元信息

PCAPNG 可保存多个接口和额外元信息；合并时必须保留接口/时间来源。

## 3. frame.number 是定位证据的稳定锚点之一

frame.number 是定位证据的稳定锚点之一；展示过滤后的行号不等于包编号。

## 4. TCP retransmission/duplicate ACK 是解析器推断，需结合序列号、方向、采集丢包和时钟判断

TCP retransmission/duplicate ACK 是解析器推断，需结合序列号、方向、采集丢包和时钟判断。

## 5. DNS 查询/响应、TLS SNI/证书、HTTP 主机与路径可关联，但缓存、复用和加密会造成可见性差异

DNS 查询/响应、TLS SNI/证书、HTTP 主机与路径可关联，但缓存、复用和加密会造成可见性差异。

## 6. 输出字段缺失可能是未解码、未包含该协议或包被截断

输出字段缺失可能是未解码、未包含该协议或包被截断；必要时审阅 Decode As 与重组设置，不能填造字段。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
