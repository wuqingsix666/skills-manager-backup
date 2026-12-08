# ZAP：知识与判断

## 1. passive scanner 分析已流经代理的消息

passive scanner 分析已流经代理的消息；没有流量的页面不能自动获得覆盖。

## 2. context、scope 与用户认证共同影响测试边界

context、scope 与用户认证共同影响测试边界；全局代理设置不能代替 context。

## 3. spider 发现链接和路径，active scanner 发送探测

spider 发现链接和路径，active scanner 发送探测；二者风险与输出不同。

## 4. 告警的 risk 与 confidence 是不同维度

告警的 risk 与 confidence 是不同维度；evidence 可能只是一段字符串，需回到原始响应上下文。

## 5. session 是本地项目状态

session 是本地项目状态；导入或重用历史会话要标明时间与应用版本。

## 6. 自动化计划字段由对应 add-on 定义，不能凭核心 README 臆造 YAML schema

自动化计划字段由对应 add-on 定义，不能凭核心 README 臆造 YAML schema。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
