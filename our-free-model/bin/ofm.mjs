#!/usr/bin/env node
/**
 * Our Free Model — WorkBuddy 移植版 CLI
 *
 * 对应上游项目 Ebony-Vinyl/dsh-our-free-model 里那条「无需登录、无需 API Key」
 * 的公共免费车道（Kilo AI 网关的 free pool）。原插件的其余能力（十渠道账号池、
 * EAC 协付、聚合渠道、看板、应用内自升级）都深度绑定 dsh 的 cordis 内核，不属于
 * 本次移植范围。
 *
 * 命令：
 *   models            列出当前可用的免费模型
 *   chat              单轮对话（--stream 流式输出）
 *   serve             起一个本地 OpenAI 兼容代理，供其它客户端接入
 *   doctor            连通性与延迟自检
 */

import http from 'node:http'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import crypto from 'node:crypto'

const BASE = (process.env.OUR_FREE_MODEL_KILO_BASE ?? 'https://api.kilo.ai/api/gateway').replace(/\/+$/, '')
const UA = 'workbuddy-our-free-model/1.0'
const STATE_DIR = path.join(os.homedir(), '.workbuddy', 'our-free-model')
const CATALOG_FILE = path.join(STATE_DIR, 'catalog.json')
const SERVE_FILE = path.join(STATE_DIR, 'serve.json')
const CATALOG_TTL_MS = 10 * 60 * 1000

const DEFAULT_MODEL = 'kilo-auto/free'

function ensureStateDir() {
  fs.mkdirSync(STATE_DIR, { recursive: true })
}

function readJson(file, fallback = null) {
  try { return JSON.parse(fs.readFileSync(file, 'utf8')) } catch { return fallback }
}

function writeJson(file, value) {
  ensureStateDir()
  fs.writeFileSync(file, JSON.stringify(value, null, 2))
}

function die(message, code = 1) {
  process.stderr.write(`${message}\n`)
  process.exit(code)
}

/** 上游 429 / 付费模型 / 网络错误都要给出能照着做的中文提示。 */
function explain(status, payload, rawText) {
  const err = payload?.error ?? {}
  const type = payload?.error_type ?? err.code ?? err.type ?? ''
  if (status === 429 || /LIMIT_REACHED|rate_limit/i.test(String(type))) {
    return '免费池配额已用完（上游按 IP 限流）。稍后重试，或换个网络出口；这不是 key 问题。'
  }
  if (/PAID_MODEL_AUTH_REQUIRED/i.test(String(type))) {
    return '这个模型不在免费池里，需要 Kilo 账号。用 `ofm.mjs models` 挑一个 free 模型。'
  }
  if (/moderation|flagged|filtered/i.test(String(err.message ?? ''))) {
    return `上游内容审核拦截：${err.message}`
  }
  const msg = err.message ?? rawText?.slice(0, 300) ?? `HTTP ${status}`
  return `上游返回 ${status}：${msg}`
}

async function fetchModels({ timeoutMs = 20000, force = false } = {}) {
  if (!force) {
    const cached = readJson(CATALOG_FILE)
    if (cached?.fetchedAt && Date.now() - cached.fetchedAt < CATALOG_TTL_MS && Array.isArray(cached.models)) {
      return { models: cached.models, cached: true }
    }
  }
  let res
  try {
    res = await fetch(`${BASE}/models`, {
      headers: { accept: 'application/json', 'user-agent': UA },
      signal: AbortSignal.timeout(timeoutMs),
    })
  } catch (error) {
    die(`拉取模型清单失败（网络层）：${error?.message ?? error}\n可以先用 --model ${DEFAULT_MODEL} 直连试试。`)
  }
  if (!res.ok) {
    const text = await res.text().catch(() => '')
    die(explain(res.status, safeJson(text), text))
  }
  const doc = await res.json().catch(() => null)
  const rows = Array.isArray(doc?.data) ? doc.data : []
  const models = rows
    .filter(m => m?.isFree === true && typeof m.id === 'string')
    .map(m => ({
      id: m.id,
      name: m.name ?? m.id,
      context: m.context_length ?? m.top_provider?.context_length ?? null,
      maxOutput: m.top_provider?.max_completion_tokens ?? null,
      trainsOnPrompts: m.mayTrainOnYourPrompts === true,
      inputModalities: m.architecture?.input_modalities ?? ['text'],
    }))
  writeJson(CATALOG_FILE, { fetchedAt: Date.now(), models })
  return { models, cached: false }
}

function safeJson(text) {
  try { return JSON.parse(text) } catch { return null }
}

function parseArgs(argv) {
  const out = { _: [] }
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i]
    if (token.startsWith('--')) {
      const [flag, inline] = token.slice(2).split('=')
      if (inline !== undefined) { out[flag] = inline; continue }
      const next = argv[i + 1]
      if (next !== undefined && !next.startsWith('--')) { out[flag] = next; i += 1 } else { out[flag] = true }
    } else {
      out._.push(token)
    }
  }
  return out
}

function buildMessages(args) {
  const prompt = args.prompt ?? args._.join(' ').trim()
  const messages = []
  if (args.system) messages.push({ role: 'system', content: String(args.system) })
  if (args.file) messages.push({ role: 'user', content: fs.readFileSync(String(args.file), 'utf8') })
  if (prompt) messages.push({ role: 'user', content: prompt })
  if (messages.length === 0 || !messages.some(m => m.role === 'user')) {
    die('缺少输入：用 --prompt "..." 或把问题直接跟在后面。')
  }
  return messages
}

function readStdinIfPiped() {
  if (process.stdin.isTTY) return null
  try { return fs.readFileSync(0, 'utf8') } catch { return null }
}

async function chat(args) {
  let prompt = args.prompt
  if (prompt === undefined) {
    const piped = readStdinIfPiped()
    if (piped && piped.trim() !== '') prompt = piped
  }
  const messages = buildMessages({ ...args, prompt })
  const model = String(args.model ?? DEFAULT_MODEL)
  const stream = args.stream === true || args.stream === 'true'
  const body = { model, messages, stream }
  if (args['max-tokens']) body.max_tokens = Number(args['max-tokens'])
  if (args.temperature) body.temperature = Number(args.temperature)
  if (args.json === true) body.response_format = { type: 'json_object' }

  let res
  try {
    res = await fetch(`${BASE}/chat/completions`, {
      method: 'POST',
      headers: { 'content-type': 'application/json', accept: stream ? 'text/event-stream' : 'application/json', 'user-agent': UA },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(300000),
    })
  } catch (error) {
    die(`请求失败（网络层）：${error?.message ?? error}`)
  }

  if (!res.ok) {
    const text = await res.text().catch(() => '')
    die(explain(res.status, safeJson(text), text))
  }

  if (!stream) {
    const doc = await res.json().catch(() => null)
    if (!doc) die('上游返回了无法解析的响应。')
    const message = doc.choices?.[0]?.message ?? {}
    const content = typeof message.content === 'string' ? message.content : ''
    if (args.json) {
      process.stdout.write(JSON.stringify({
        model: doc.model ?? model,
        content,
        reasoning: message.reasoning ?? null,
        usage: doc.usage ?? null,
        finishReason: doc.choices?.[0]?.finish_reason ?? null,
      }, null, 2) + '\n')
    } else {
      process.stdout.write(content + (content.endsWith('\n') ? '' : '\n'))
    }
    return
  }

  // 流式：SSE 逐块打印，`: KILO PROCESSING` 之类的注释行直接跳过。
  const decoder = new TextDecoder()
  let buffer = ''
  let reasoningOpen = false
  for await (const chunk of res.body) {
    buffer += decoder.decode(chunk, { stream: true })
    let newline
    while ((newline = buffer.indexOf('\n')) !== -1) {
      const line = buffer.slice(0, newline).trim()
      buffer = buffer.slice(newline + 1)
      if (line === '' || line.startsWith(':')) continue
      if (!line.startsWith('data:')) continue
      const data = line.slice(5).trim()
      if (data === '[DONE]') continue
      const payload = safeJson(data)
      const delta = payload?.choices?.[0]?.delta ?? {}
      if (delta.reasoning && args.showReasoning) {
        if (!reasoningOpen) { process.stdout.write('\n[思考] '); reasoningOpen = true }
        process.stdout.write(delta.reasoning)
      }
      if (typeof delta.content === 'string' && delta.content !== '') {
        if (reasoningOpen) { process.stdout.write('\n[回答] '); reasoningOpen = false }
        process.stdout.write(delta.content)
      }
    }
  }
  process.stdout.write('\n')
}

async function doctor() {
  const started = Date.now()
  let listing
  try {
    listing = await fetchModels({ force: true })
  } catch (error) {
    die(`清单拉取失败：${error?.message ?? error}`)
  }
  const listMs = Date.now() - started
  process.stdout.write(`网关       ${BASE}\n`)
  process.stdout.write(`连通性     正常（${listMs}ms）\n`)
  process.stdout.write(`免费模型   ${listing.models.length} 个\n`)

  const probe = process.argv.includes('--probe')
  if (!probe) {
    process.stdout.write('对话探测   跳过（加 --probe 实测一次对话）\n')
    return
  }
  const t0 = Date.now()
  const res = await fetch(`${BASE}/chat/completions`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'user-agent': UA },
    body: JSON.stringify({ model: DEFAULT_MODEL, messages: [{ role: 'user', content: '只回复：OK' }], stream: false }),
    signal: AbortSignal.timeout(90000),
  }).catch(error => die(`对话探测失败：${error?.message ?? error}`))
  const text = await res.text()
  if (!res.ok) die(explain(res.status, safeJson(text), text))
  const doc = safeJson(text)
  process.stdout.write(`对话探测   成功（${Date.now() - t0}ms，实际路由到 ${doc?.model ?? '?'}）\n`)
}

function serve(args) {
  const port = Number(args.port ?? 18900)
  const host = String(args.host ?? '127.0.0.1')
  const state = readJson(SERVE_FILE, {}) ?? {}
  let key = args.key ? String(args.key) : state.key
  if (!key) {
    key = 'ofm-' + crypto.randomBytes(24).toString('base64url')
    writeJson(SERVE_FILE, { ...state, key })
  }
  if (args.key) writeJson(SERVE_FILE, { ...state, key })

  const json = (res, status, payload) => {
    const body = JSON.stringify(payload)
    res.writeHead(status, { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) })
    res.end(body)
  }
  const authorized = req => {
    const bearer = String(req.headers.authorization ?? '').replace(/^Bearer\s+/i, '')
    const headerKey = String(req.headers['x-api-key'] ?? '')
    const presented = bearer || headerKey
    if (presented.length !== key.length) return false
    return crypto.timingSafeEqual(Buffer.from(presented), Buffer.from(key))
  }

  const server = http.createServer(async (req, res) => {
    const url = new URL(req.url ?? '/', `http://${host}:${port}`)
    const route = url.pathname.replace(/\/+$/, '') || '/'
    res.setHeader('access-control-allow-origin', '*')
    res.setHeader('access-control-allow-headers', 'authorization, content-type, x-api-key')
    if (req.method === 'OPTIONS') { res.writeHead(204); res.end(); return }
    if (route === '/health') { json(res, 200, { ok: true, service: 'our-free-model-workbuddy' }); return }
    if (!authorized(req)) { json(res, 401, { error: { message: 'invalid api key', type: 'invalid_request_error' } }); return }

    if (req.method === 'GET' && (route === '/v1/models' || route === '/models')) {
      const { models } = await fetchModels()
      json(res, 200, {
        object: 'list',
        data: models.map(m => ({
          id: m.id, object: 'model', owned_by: 'kilo-free', name: m.name,
          context_length: m.context, may_train_on_your_prompts: m.trainsOnPrompts,
        })),
      })
      return
    }

    if (req.method === 'POST' && (route === '/v1/chat/completions' || route === '/chat/completions')) {
      const chunks = []
      for await (const chunk of req) chunks.push(chunk)
      const raw = Buffer.concat(chunks).toString('utf8')
      const payload = safeJson(raw)
      if (!payload) { json(res, 400, { error: { message: 'body must be JSON', type: 'invalid_request_error' } }); return }
      let upstream
      try {
        upstream = await fetch(`${BASE}/chat/completions`, {
          method: 'POST',
          headers: { 'content-type': 'application/json', accept: payload.stream ? 'text/event-stream' : 'application/json', 'user-agent': UA },
          body: JSON.stringify(payload),
          signal: AbortSignal.timeout(300000),
        })
      } catch (error) {
        json(res, 502, { error: { message: `upstream transport: ${error?.message ?? error}`, type: 'server_error' } })
        return
      }
      if (!upstream.ok) {
        const text = await upstream.text().catch(() => '')
        json(res, upstream.status, { error: { message: explain(upstream.status, safeJson(text), text), type: 'upstream_error' } })
        return
      }
      if (payload.stream) {
        res.writeHead(200, { 'content-type': 'text/event-stream; charset=utf-8', 'cache-control': 'no-cache', connection: 'keep-alive' })
        for await (const chunk of upstream.body) res.write(chunk)
        res.end()
        return
      }
      const text = await upstream.text()
      res.writeHead(200, { 'content-type': 'application/json', 'content-length': Buffer.byteLength(text) })
      res.end(text)
      return
    }

    json(res, 404, { error: { message: `no route for ${req.method} ${route}`, type: 'invalid_request_error' } })
  })

  server.listen(port, host, () => {
    process.stdout.write(`Our Free Model (WorkBuddy) 代理已启动\n`)
    process.stdout.write(`  baseURL   http://${host}:${port}/v1\n`)
    process.stdout.write(`  apiKey    ${key}\n`)
    process.stdout.write(`  端点      GET /v1/models · POST /v1/chat/completions · GET /health\n`)
    process.stdout.write(`  停止      Ctrl+C\n`)
  })
  server.on('error', error => die(`监听失败：${error?.message ?? error}`))
}

async function main() {
  const argv = process.argv.slice(2)
  const command = argv[0] && !argv[0].startsWith('--') ? argv[0] : 'chat'
  const args = parseArgs(command === argv[0] ? argv.slice(1) : argv)

  switch (command) {
    case 'models': {
      const { models, cached } = await fetchModels({ force: args.refresh === true })
      if (args.json) { process.stdout.write(JSON.stringify(models, null, 2) + '\n'); return }
      process.stdout.write(`免费模型 ${models.length} 个${cached ? '（缓存）' : ''}：\n`)
      const width = Math.max(...models.map(m => m.id.length), 4)
      for (const m of models) {
        const ctx = m.context ? `${Math.round(m.context / 1000)}k` : '-'
        const train = m.trainsOnPrompts ? '可能用于训练' : '不训练'
        process.stdout.write(`  ${m.id.padEnd(width)}  ctx=${ctx.padEnd(6)} ${train}\n`)
      }
      process.stdout.write(`\n默认模型 ${DEFAULT_MODEL}（自动路由到当前可用的免费模型）\n`)
      return
    }
    case 'chat': return chat(args)
    case 'serve': return serve(args)
    case 'doctor': return doctor()
    case 'help': case '--help': case '-h':
      process.stdout.write(`用法：
  ofm.mjs models [--json] [--refresh]
  ofm.mjs chat --model <id> --prompt "..." [--stream] [--system "..."] [--max-tokens N] [--json]
  ofm.mjs serve [--port 18900] [--key <key>]
  ofm.mjs doctor [--probe]
`)
      return
    default:
      die(`未知命令：${command}\n可用：models | chat | serve | doctor`)
  }
}

main().catch(error => die(error?.stack ?? String(error)))
