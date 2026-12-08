# fscan：知识与判断

## 1. 扫描能力、认证尝试、利用能力和本地插件是不同风险层，发现工具标志不自动决定行为边界

扫描能力、认证尝试、利用能力和本地插件是不同风险层，发现工具标志不自动决定行为边界。

## 2. -nobr 只关闭暴力认证相关流程

-nobr 只关闭暴力认证相关流程；-nopoc、-noredis、扫描 mode 和插件实现仍需分别审阅。

## 3. -t 是端口扫描并发，-mt 是模块并发

-t 是端口扫描并发，-mt 是模块并发；-rate/-maxpkts 是另一组预算约束。

## 4. -time/-wt/-gt 分别涉及不同超时层，过短会增加漏报，不能省略报告中的采集参数

-time/-wt/-gt 分别涉及不同超时层，过短会增加漏报，不能省略报告中的采集参数。

## 5. SDK DefaultSafePlugins、IsSafePlugin 与 PluginCapabilities 是选型辅助，不是无副作用证明

SDK DefaultSafePlugins、IsSafePlugin 与 PluginCapabilities 是选型辅助，不是无副作用证明。

## 6. TXT 实时输出、结构化 Result 和 ScanReport/TaskID 用于不同消费方式

TXT 实时输出、结构化 Result 和 ScanReport/TaskID 用于不同消费方式；报告应保留失败与取消状态。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
