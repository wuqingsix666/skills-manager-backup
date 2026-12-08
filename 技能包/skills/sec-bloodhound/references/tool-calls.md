# BloodHound CE：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| GET /api/version | 认证请求 → 服务版本 | 只读元信息 | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| GET /api/v2/search | 查询条件 → 节点/实体搜索结果 | GraphDBRead；参数见 search.go | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| GET /api/v2/graphs/shortest-path | 起终点及过滤条件 → 图路径 | 只读，具体参数由 pathfinding.go 定义 | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| POST /api/v2/graphs/cypher | 查询 body → 图结果 | 查询接口虽为 POST，权限仍是 GraphDBRead；审阅查询内容 | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| GET /api/v2/file-upload / accepted-types | 导入任务/接受格式列表 | 只读状态；start/upload/end 是变更流程 | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| GET /api/v2/saved-queries / export | 已保存查询 → 清单/导出 | 与 POST 创建/导入区分 | [源码](evidence/cmd/api/src/api/registration/v2.go) |
| /api/v2/swagger | 当前服务 API 文档 | 按实际鉴权与 schema 核对 | [源码](evidence/cmd/api/src/api/registration/v2.go) |

## 本地示例

离线读取 REST 路由及查询实现：
```sh
python scripts/read_upstream.py read cmd/api/src/api/registration/v2.go --max-chars 26000
python scripts/read_upstream.py read cmd/api/src/api/v2/pathfinding.go --max-chars 20000
```
本包未连接 AD、运行 collector 或导入/修改服务数据库。

## 固定源码定位

### cmd/api/src/api/registration/v2.go

- [L118](evidence/cmd/api/src/api/registration/v2.go#L118) / [上游 L118](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L118)：`routerInst.GET("/api/v2/file-upload", resources.ListIngestJobs).RequireAuth()`
- [L119](evidence/cmd/api/src/api/registration/v2.go#L119) / [上游 L119](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L119)：`routerInst.GET("/api/v2/file-upload/accepted-types", resources.ListAcceptedFileUploadTypes).RequireAuth()`
- [L120](evidence/cmd/api/src/api/registration/v2.go#L120) / [上游 L120](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L120)：`routerInst.POST("/api/v2/file-upload/start", resources.StartIngestJob).RequirePermissions(permissions.GraphDBIngestManage)`
- [L121](evidence/cmd/api/src/api/registration/v2.go#L121) / [上游 L121](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L121)：`routerInst.POST(fmt.Sprintf("/api/v2/file-upload/{%s}", v2.FileUploadJobIdPathParameterName), resources.ProcessIngestTask).RequirePermissions(permissions.GraphDBIngestManage)`
- [L122](evidence/cmd/api/src/api/registration/v2.go#L122) / [上游 L122](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L122)：`routerInst.GET(fmt.Sprintf("/api/v2/file-upload/{%s}/completed-tasks", v2.FileUploadJobIdPathParameterName), resources.GetCompletedTasks).RequirePermissions(permissions.GraphDBIngestRead)`
- [L123](evidence/cmd/api/src/api/registration/v2.go#L123) / [上游 L123](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L123)：`routerInst.POST(fmt.Sprintf("/api/v2/file-upload/{%s}/end", v2.FileUploadJobIdPathParameterName), resources.EndIngestJob).RequirePermissions(permissions.GraphDBIngestManage)`
- [L129](evidence/cmd/api/src/api/registration/v2.go#L129) / [上游 L129](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L129)：`routerInst.GET("/api/version", v2.GetVersion).RequireAuth(),`
- [L139](evidence/cmd/api/src/api/registration/v2.go#L139) / [上游 L139](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L139)：`routerInst.GET("/api/v2/search", resources.SearchHandler).RequirePermissions(permissions.GraphDBRead),`
- [L169](evidence/cmd/api/src/api/registration/v2.go#L169) / [上游 L169](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L169)：`routerInst.POST("/api/v2/asset-group-tags/search", resources.SearchAssetGroupTags).CheckFeatureFlag(resources.DB, appcfg.FeatureTierManagement).RequirePermissions(permissions.GraphDBRead).RequireAllEnvironmentA`
- [L195](evidence/cmd/api/src/api/registration/v2.go#L195) / [上游 L195](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L195)：`routerInst.GET("/api/v2/graphs/shortest-path", resources.GetShortestPath).Queries(params.StartNode.String(), params.StartNode.RouteMatcher(), params.EndNode.String(), params.EndNode.RouteMatcher()).RequirePermi`
- [L204](evidence/cmd/api/src/api/registration/v2.go#L204) / [上游 L204](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L204)：`routerInst.POST("/api/v2/graphs/cypher", resources.CypherQuery).RequirePermissions(permissions.GraphDBRead),`
- [L205](evidence/cmd/api/src/api/registration/v2.go#L205) / [上游 L205](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go#L205)：`routerInst.GET("/api/v2/saved-queries", resources.ListSavedQueries).RequirePermissions(permissions.SavedQueriesRead),`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
