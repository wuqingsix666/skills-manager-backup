---
name: our-free-model
slug: our-free-model
version: 1.0.0
display_name: 免费模型通道
display_name_en: Our Free Model Bridge
description: 免登录、免 API Key 调用公共免费模型池（DeepSeek/Kimi/Nemotron 等 11 个 free 模型），可直接对话，也可起本地 OpenAI 兼容代理给其它客户端用。当用户提到"免费模型""白嫖模型""免 key 模型""our free model""走免费通道"，或要把某个问题交给免费模型处理时调用。
---

# Our Free Model — WorkBuddy 移植版

上游项目 `Ebony-Vinyl/dsh-our-free-model` 是 DeepSeek Harness（dsh）的插件，几千行代码深度绑定 dsh 的 cordis 内核、模型注册表、凭据服务与 Web UI。WorkBuddy 没有等价的「模型 provider 插件」机制，所以这里移植的是它里面**可以独立存在**的部分：那条**无需账号、无需 API Key** 的公共免费车道（Kilo AI 网关的 free pool），封装成一个零依赖的 WorkBuddy 技能。

## 快速开始

所有命令在技能目录下执行，或直接用绝对路径：

```bash
node bin/ofm.mjs models                 # 列当前可用的免费模型（缓存 10 分钟）
node bin/ofm.mjs models --refresh       # 强制刷新
node bin/ofm.mjs chat --prompt "问题"    # 单轮对话（默认模型 kilo-auto/free）
node bin/ofm.mjs chat --model <id> --prompt "问题" --stream
node bin/ofm.mjs doctor --probe         # 连通性 + 一次真实对话自检
```

默认模型 `kilo-auto/free` 会自动路由到当前可用的免费模型，优先用它；只有需要特定能力（长上下文、代码、多模态）时才指定具体 id。

## 参数

| 参数 | 说明 |
|---|---|
| `--model <id>` | 模型 id，取自 `models` 输出 |
| `--prompt "..."` | 问题正文；也可直接跟在命令后，或从 stdin 管道传入 |
| `--system "..."` | 系统提示词 |
| `--file <path>` | 把文件内容作为用户消息附上 |
| `--stream` | 流式输出；加 `--showReasoning` 可同时打印思考过程 |
| `--json` | 输出结构化结果（content / reasoning / usage），便于解析 |
| `--max-tokens N` / `--temperature X` | 生成参数 |

## 代理模式（给其它客户端用）

```bash
node bin/ofm.mjs serve --port 18900
```

输出 `baseURL http://127.0.0.1:18900/v1` 和一把自动生成并持久化的 `apiKey`（存在 `~/.workbuddy/our-free-model/serve.json`）。支持：

- `GET /v1/models`
- `POST /v1/chat/completions`（流式与非流式都透传）
- `GET /health`

任何 OpenAI 兼容客户端（其它 harness、脚本、桌面客户端）都能把 baseURL 指过来。**注意**：代理默认只监听 127.0.0.1，且必须带 key，不要改成 0.0.0.0 暴露到局域网。

## 使用建议

- 适合：一次性问答、文本改写/摘要、草稿生成、给主模型做「第二意见」、批量小任务。
- 不适合：需要工具调用/文件操作的正式任务（免费池没有可靠的 tool_calls 语义），以及任何含密钥、身份证、客户数据的内容。
- 免费池是公共资源，**prompt 可能被上游记录并用于训练**（模型清单里 `mayTrainOnYourPrompts` 字段为 true）。敏感内容一律不要发。
- 配额按 IP 限流，触发时返回 429，技能会提示「稍后重试或换网络出口」；这不是 key 问题。

## 常见错误

| 现象 | 原因 |
|---|---|
| `免费池配额已用完` | 429 限流，等额度恢复或换出口 |
| `这个模型不在免费池里` | 选了付费 id，用 `models` 重新挑 |
| `拉取模型清单失败（网络层）` | 出网被拦，可 `--model kilo-auto/free` 直连试探 |

## 未移植的部分

原始 dsh 插件的这些能力依赖 dsh 内核，**没有**搬过来：十个账号渠道（TRAE/Qoder/Cline 等）、EAC 协付通道、聚合渠道（自带 Key 的 76 家提供商）、OpenCode Zen 指纹车道、应用内自升级与验签、十一页设置界面与用量看板、RTK token 压缩、`combo:` 降级链。详见同目录 `README.md`。
