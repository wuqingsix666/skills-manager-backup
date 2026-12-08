# Sliver：知识与判断

## 1. operator client、server 与 implant 是不同信任边界

operator client、server 与 implant 是不同信任边界；RPC 读操作与终端动作权限要分别理解。

## 2. session 常用于实时交互，beacon 以异步任务/取回结果工作

session 常用于实时交互，beacon 以异步任务/取回结果工作；下发、接收、执行和结果返回有不同时间。

## 3. jobs 表示服务端活动任务/监听等，并不等于 endpoint 执行成功

jobs 表示服务端活动任务/监听等，并不等于 endpoint 执行成功。

## 4. RPC 的 Empty 请求仍可能是服务器访问

RPC 的 Empty 请求仍可能是服务器访问；“无参数”不等于本地或离线。

## 5. 返回结果应关联 task/session/beacon ID 与操作员，网络中断和取消不能冒充成功

返回结果应关联 task/session/beacon ID 与操作员，网络中断和取消不能冒充成功。

## 6. 检测评估关注可观测事件和防守结果

检测评估关注可观测事件和防守结果；框架支持某传输不代表在当前环境可达或不可检测。

## 使用知识时的证据顺序

本地固定源码/配置定义 → 对应版本帮助或 schema → 用户实际输出 → 对结论的复核。宣传描述、工具成功退出与发现计数不能单独证明风险。补充依据见 [项目分析的来源表](analysis.md#已审阅的固定来源)。
