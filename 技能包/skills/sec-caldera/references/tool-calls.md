# CALDERA：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| python server.py --help | 无运行任务 → 启动参数帮助 | 在依赖具备时；不附带 --fresh/--insecure | [源码](evidence/server.py) |
| --environment / --plugins / --log | 环境配置、插件列表、日志级别 | 影响实际启动，先做配置审阅 | [源码](evidence/server.py) |
| v2 子应用 GET /health | 无 body → 服务健康信息 | 部署的挂载前缀以注册代码为准 | [源码](evidence/app/api/v2/handlers/health_api.py) |
| v2 子应用 GET /abilities 与 /abilities/{ability_id} | 查询/ID → 能力对象 | POST/PUT/PATCH/DELETE 是变更接口 | [源码](evidence/app/api/v2/handlers/ability_api.py) |
| v2 子应用 GET /operations / /operations/{id} | 查询/ID → operation 状态 | 不创建新演练实例 | [源码](evidence/app/api/v2/handlers/operation_api.py) |
| POST /operations/{id}/report 与 /event-logs | 已有 operation ID/输出参数 → 报告/事件 | handler 生成结果，检查输出参数 | [源码](evidence/app/api/v2/handlers/operation_api.py) |
| GET /operations/{id}/links/{link_id}/result | 已有操作与链项 ID → 执行结果 | 与 PATCH link 状态、创建 potential-links 区分 | [源码](evidence/app/api/v2/handlers/operation_api.py) |
| .gitmodules / conf/default.yml | 插件 URL/路径与核心配置 | 配置可能含服务凭据，只给字段说明 | [源码](evidence/conf/default.yml) |

## 本地示例

离线审阅核心参数与能力路由：
```sh
python scripts/read_upstream.py read server.py --max-chars 18000
python scripts/read_upstream.py read app/api/v2/handlers/ability_api.py --max-chars 12000
```
没有启动 C2、部署 agent 或新建 operation。

## 固定源码定位

### .gitmodules

- [L1](evidence/.gitmodules#L1) / [上游 L1](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L1)：`[submodule "plugins/sandcat"]`
- [L4](evidence/.gitmodules#L4) / [上游 L4](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L4)：`[submodule "plugins/stockpile"]`
- [L7](evidence/.gitmodules#L7) / [上游 L7](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L7)：`[submodule "plugins/ssl"]`
- [L10](evidence/.gitmodules#L10) / [上游 L10](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L10)：`[submodule "plugins/caltack"]`
- [L13](evidence/.gitmodules#L13) / [上游 L13](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L13)：`[submodule "plugins/compass"]`
- [L16](evidence/.gitmodules#L16) / [上游 L16](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L16)：`[submodule "plugins/access"]`
- [L19](evidence/.gitmodules#L19) / [上游 L19](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L19)：`[submodule "plugins/atomic"]`
- [L22](evidence/.gitmodules#L22) / [上游 L22](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L22)：`[submodule "plugins/response"]`
- [L25](evidence/.gitmodules#L25) / [上游 L25](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L25)：`[submodule "plugins/gameboard"]`
- [L28](evidence/.gitmodules#L28) / [上游 L28](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L28)：`[submodule "plugins/manx"]`
- [L31](evidence/.gitmodules#L31) / [上游 L31](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L31)：`[submodule "plugins/training"]`
- [L34](evidence/.gitmodules#L34) / [上游 L34](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules#L34)：`[submodule "plugins/builder"]`

### server.py

- [L205](evidence/server.py#L205) / [上游 L205](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L205)：`parser.add_argument(`
- [L207](evidence/server.py#L207) / [上游 L207](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L207)：`"--environment",`
- [L212](evidence/server.py#L212) / [上游 L212](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L212)：`parser.add_argument(`
- [L214](evidence/server.py#L214) / [上游 L214](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L214)：`"--log",`
- [L220](evidence/server.py#L220) / [上游 L220](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L220)：`parser.add_argument(`
- [L221](evidence/server.py#L221) / [上游 L221](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L221)：`"--fresh",`
- [L227](evidence/server.py#L227) / [上游 L227](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L227)：`parser.add_argument(`
- [L229](evidence/server.py#L229) / [上游 L229](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L229)：`"--plugins",`
- [L235](evidence/server.py#L235) / [上游 L235](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L235)：`parser.add_argument(`
- [L236](evidence/server.py#L236) / [上游 L236](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L236)：`"--insecure",`
- [L242](evidence/server.py#L242) / [上游 L242](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L242)：`parser.add_argument(`
- [L247](evidence/server.py#L247) / [上游 L247](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py#L247)：`parser.add_argument(`

### app/api/v2/handlers/ability_api.py

- [L18](evidence/app/api/v2/handlers/ability_api.py#L18) / [上游 L18](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L18)：`router.add_get('/abilities', self.get_abilities)`
- [L19](evidence/app/api/v2/handlers/ability_api.py#L19) / [上游 L19](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L19)：`router.add_get('/abilities/{ability_id}', self.get_ability_by_id)`
- [L20](evidence/app/api/v2/handlers/ability_api.py#L20) / [上游 L20](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L20)：`router.add_post('/abilities', self.create_ability)`
- [L21](evidence/app/api/v2/handlers/ability_api.py#L21) / [上游 L21](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L21)：`router.add_put('/abilities/{ability_id}', self.create_or_update_ability)`
- [L22](evidence/app/api/v2/handlers/ability_api.py#L22) / [上游 L22](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L22)：`router.add_patch('/abilities/{ability_id}', self.update_ability)`
- [L23](evidence/app/api/v2/handlers/ability_api.py#L23) / [上游 L23](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py#L23)：`router.add_delete('/abilities/{ability_id}', self.delete_ability)`

### app/api/v2/handlers/health_api.py

- [L18](evidence/app/api/v2/handlers/health_api.py#L18) / [上游 L18](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/health_api.py#L18)：`router.add_get('/health', self.get_health_info)`

### app/api/v2/handlers/operation_api.py

- [L23](evidence/app/api/v2/handlers/operation_api.py#L23) / [上游 L23](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L23)：`router.add_get('/operations', self.get_operations)`
- [L24](evidence/app/api/v2/handlers/operation_api.py#L24) / [上游 L24](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L24)：`router.add_get('/operations/summary', self.get_operations_summary)`
- [L25](evidence/app/api/v2/handlers/operation_api.py#L25) / [上游 L25](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L25)：`router.add_get('/operations/{id}', self.get_operation_by_id)`
- [L26](evidence/app/api/v2/handlers/operation_api.py#L26) / [上游 L26](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L26)：`router.add_post('/operations', self.create_operation)`
- [L27](evidence/app/api/v2/handlers/operation_api.py#L27) / [上游 L27](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L27)：`router.add_patch('/operations/{id}', self.update_operation)`
- [L28](evidence/app/api/v2/handlers/operation_api.py#L28) / [上游 L28](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L28)：`router.add_delete('/operations/{id}', self.delete_operation)`
- [L29](evidence/app/api/v2/handlers/operation_api.py#L29) / [上游 L29](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L29)：`router.add_post('/operations/{id}/report', self.get_operation_report)`
- [L30](evidence/app/api/v2/handlers/operation_api.py#L30) / [上游 L30](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L30)：`router.add_post('/operations/{id}/event-logs', self.get_operation_event_logs)`
- [L31](evidence/app/api/v2/handlers/operation_api.py#L31) / [上游 L31](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L31)：`router.add_get('/operations/{id}/links', self.get_operation_links)`
- [L32](evidence/app/api/v2/handlers/operation_api.py#L32) / [上游 L32](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L32)：`router.add_get('/operations/{id}/links/{link_id}', self.get_operation_link)`
- [L33](evidence/app/api/v2/handlers/operation_api.py#L33) / [上游 L33](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L33)：`router.add_get('/operations/{id}/links/{link_id}/result', self.get_operation_link_result)`
- [L34](evidence/app/api/v2/handlers/operation_api.py#L34) / [上游 L34](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py#L34)：`router.add_patch('/operations/{id}/links/{link_id}', self.update_operation_link)`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
