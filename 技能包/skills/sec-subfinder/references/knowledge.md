# Subfinder：知识与判断

## 1. 来源覆盖决定召回率，-all 增加来源但不保证更多有效域名

来源覆盖决定召回率，-all 增加来源但不保证更多有效域名。

## 2. -recursive 只使用支持递归的来源，不等同于强制暴力生成子域

-recursive 只使用支持递归的来源，不等同于强制暴力生成子域。

## 3. -active 将解析验证引入流程

-active 将解析验证引入流程；IP 输出和去 wildcard 依赖这一层，而非提供商原始记录。

## 4. provider-config.yaml 含密钥，应使用实际字段结构审阅且不输出 key

provider-config.yaml 含密钥，应使用实际字段结构审阅且不输出 key。

## 5. JSONL + collect-sources 比纯域名列表更适合证据追溯

JSONL + collect-sources 比纯域名列表更适合证据追溯。

## 6. 根域后缀匹配要有标签边界

根域后缀匹配要有标签边界；badexample.com 不是 example.com 的子域。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
