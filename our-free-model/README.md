# our-free-model（WorkBuddy 移植版）

把 [`Ebony-Vinyl/dsh-our-free-model`](https://github.com/Ebony-Vinyl/dsh-our-free-model) 的免费模型通道，移植成 WorkBuddy 可直接使用的技能。

## 为什么是「部分移植」

原项目是 dsh（DeepSeek Harness）的插件，结构上是一组 cordis 插件：通过 `ctx` 注入 `dsh-llm`、`dsh-credentials`、Web 服务器、命令系统，注册 provider 与十几个前端路由，并在浏览器端挂一个设置界面。WorkBuddy 的扩展点是技能（skill）与连接器（connector/MCP），没有「往内核注册模型 provider」的接口，所以原插件的宿主耦合部分无法平移。

能平移的是它内部**唯一不依赖 dsh 的东西**：Kilo AI 公共网关的免费池。这段逻辑在 `src/kilo.js` 里就是「固定 base URL + 一个普通 POST」，无 key、无登录、无指纹门。

## 对照表

| 原插件能力 | 本移植版 |
|---|---|
| 免费公共车道（Kilo free pool） | ✅ 直接调用 |
| 本地 OpenAI 兼容转发端口 | ✅ `ofm.mjs serve`（127.0.0.1 + 强制 key） |
| Anthropic `/v1/messages` 兼容 | ❌ 未移植（WorkBuddy 不消费该协议） |
| OpenCode Zen 车道（带指纹门） | ❌ 未移植，逆向成本高且易被上游策略打断 |
| 十渠道账号池（TRAE/Qoder/Cline…） | ❌ 未移植（需各自登录态） |
| EAC 协付、聚合渠道、`combo:` 降级链 | ❌ 未移植 |
| 应用内自升级 + Ed25519 验签 | ❌ 未移植（技能由 WorkBuddy 管理） |
| 十一页毛玻璃设置界面、用量看板 | ❌ 未移植（CLI + SKILL.md 取代） |
| RTK token 压缩、caveman 提示压缩 | ❌ 未移植 |

## 实现要点

- **零依赖**：只用 Node 内置 `fetch`/`http`，Node ≥ 18 即可（本机为 22.22.2）。
- **模型清单**：`GET {base}/models`，筛 `isFree === true`，缓存到 `~/.workbuddy/our-free-model/catalog.json`，TTL 10 分钟。
- **对话**：`POST {base}/chat/completions`，兼容 SSE 流式，跳过网关的 `: KILO PROCESSING` 注释行。
- **代理**：可选 key（首次自动生成并持久化），常量时间比较，仅监听回环地址。
- **错误分类**：429 限流、付费模型、内容审核、传输失败分别给中文可执行提示。

## 目录

```
~/.workbuddy/skills/our-free-model/
├── SKILL.md          # 技能入口（WorkBuddy 读取的元数据与用法）
├── README.md         # 本文件：移植边界与实现说明
└── bin/ofm.mjs       # 全部实现（约 400 行）
~/.workbuddy/our-free-model/
├── catalog.json      # 模型清单缓存
└── serve.json        # 代理密钥
```

## 环境变量

| 变量 | 默认值 |
|---|---|
| `OUR_FREE_MODEL_KILO_BASE` | `https://api.kilo.ai/api/gateway` |

换网关（例如自建反代）时改这个变量即可，不用动代码。

## 免责声明

免费池是上游提供的公共资源，其模型卡明确声明 **prompt 可能被记录并用于改进服务**。不要通过本技能发送密码、密钥、身份证件、客户数据或商业机密。配额按 IP 限流，429 属正常现象。
