# 二账号 HTTP 对象授权靶场

本轮原创新建的 Python 标准库靶场，仅在 `127.0.0.1` 的系统随机端口启动，只包含 alice/bob 与两个合成便笺。脚本退出自动停止本次服务，没有外部 URL、固定公网端口、用户数据库或客户账号。请求器不使用系统代理，也不跟随重定向。

从本项目根目录运行：

```powershell
python -B skills/asa-web-api-practice/scripts/api_authz_lab.py --demo
python -B skills/asa-web-api-practice/scripts/test_api_authz_lab.py
```

本机 Python 商店占位入口不可用时，以现有 runtime 完整路径替代。Windows 路径记录在项目 README，不需另装工具或 Docker。

| 请求 | 缺陷版 | 修复版 |
| --- | --- | --- |
| 未认证读取 alpha | 401，无便笺内容 | 401，无便笺内容 |
| alice 读取自己 alpha | 200，alice 便笺 | 200，alice 便笺 |
| alice 读取 bob 的 bravo | 200，bob 合成便笺 | 403，无便笺内容 |
| bob 读取自己 bravo | 200，bob 便笺 | 200，bob 便笺 |

缺陷版只有“身份存在”检查，修复版另检查每个对象的 owner。矩阵保持请求与对象不变，便于判断修复是否阻止跨所有者访问并保留合法功能。不要仅根据状态码确认问题：同时比对合成对象内容、归属与检查位置。

演示打印 8 行实际 HTTP 结果，authority 固定 `synthetic_local_fixture`；它不是实际网站或 crAPI 的漏洞证明。测试还检查双向对象访问、伪造客户端身份头无效、错误凭据、路由边界、未知对象和拒绝 POST。所有 `fixture-*` 值均为公开合成凭据。

未覆盖项：真实身份系统、JWT 验签、CSRF、功能权限、字段授权、跨租户完整链路、缓存/导出变体、速率限制和并发。crAPI 的 Docker/JDK 等环境本轮没有搭建或运行。进一步测试路线见 [方法](method.md) 与 [来源](sources.md)。

源码：[HTTP 靶场](../scripts/api_authz_lab.py)、[回归测试](../scripts/test_api_authz_lab.py)。代码由本项目原创，不含真实攻击目标配置。
