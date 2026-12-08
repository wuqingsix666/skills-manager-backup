# Aircrack-ng：知识与判断

## 1. SSID 是网络名，BSSID 标识无线接入点接口

SSID 是网络名，BSSID 标识无线接入点接口；同 SSID 可有多个 AP，不能只用名称当范围边界。

## 2. WEP、WPA/WPA2-PSK、Enterprise、WPA3 的认证/加密机制不同，审计证据与工具适配不同

WEP、WPA/WPA2-PSK、Enterprise、WPA3 的认证/加密机制不同，审计证据与工具适配不同。

## 3. 握手/PMKID 等材料需要匹配网络与客户端上下文

握手/PMKID 等材料需要匹配网络与客户端上下文；捕获文件存在不证明可做有效离线验证。

## 4. monitor、promiscuous、injection 是不同能力

monitor、promiscuous、injection 是不同能力；设备能抓普通流量不代表支持注入。

## 5. airdecap-ng 基于用户已有密钥处理捕获文件

airdecap-ng 基于用户已有密钥处理捕获文件；这与恢复未知口令不同。

## 6. 信道、信号强度、丢包和抓包时段影响可见性

信道、信号强度、丢包和抓包时段影响可见性；未捕获到某交换不证明其未发生。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
