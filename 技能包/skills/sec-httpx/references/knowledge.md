# httpx：知识与判断

## 1. 原始 input、探测 URL 与 final URL 保留三者关系

原始 input、探测 URL 与 final URL 保留三者关系；重定向链决定实际访问范围。

## 2. 200 可能是登录页、统一错误或 WAF 页面

200 可能是登录页、统一错误或 WAF 页面；状态码不能独立证明业务可用。

## 3. content-length、body hash、favicon hash 和技术标签用途不同

content-length、body hash、favicon hash 和技术标签用途不同；hash 相同只提示相似，不能证明同一应用。

## 4. TLS 证书 SAN 中的域名是关联线索，不能自动纳入授权范围

TLS 证书 SAN 中的域名是关联线索，不能自动纳入授权范围。

## 5. -no-fallback/-no-fallback-scheme 等参数改变协议策略，应按当前帮助解释

-no-fallback/-no-fallback-scheme 等参数改变协议策略，应按当前帮助解释。

## 6. 保存 response 与截图可能包含 token/个人信息

保存 response 与截图可能包含 token/个人信息；报告只保留必要证据字段并脱敏。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
