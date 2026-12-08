# RsaCtfTool 原始工具调用

本文件针对固定提交 `c107d86e6aa87f029ce77244debb895da20522d1`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI 与本地读取
```text
RsaCtfTool --help
RsaCtfTool --dumpkey --key E:/samples/public.pem
```
第二项读取并显示密钥参数；原文还给出 `--dumpkey --ext --key` 显示扩展 CRT 参数。仅使用公钥合成样本演示。

## 保留的接口形态
`--publickey <file>`、`--private`、`--decryptfile <file>`、`--attack <name>`、`--createpub -n <integer> -e <integer>`、`--dumpkey --key <file>`、`--isroca --publickey <file>`。这些参数各自有数学和副作用前提，不在查看任务中自动组合运行。
`--attack factordb` 可涉及在线服务，`--sendtofdb` 会提交数据；不属于上述本地读取例。

## 证据
README.md:17–27 定位和 semiprime/时间限制；29–37 CLI；41–44 依赖；61–97 方法分类；125–130 dump；145 起外部提交示例。原始攻击实现完整保留在 archive；本 skill 不提供万能“解密”接口或声称原生 MCP。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

