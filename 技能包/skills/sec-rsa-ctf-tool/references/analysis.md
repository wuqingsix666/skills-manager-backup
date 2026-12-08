# RsaCtfTool 独立分析

## 核心与架构

RsaCtfTool 聚合多种弱 RSA 分析和整数分解方法，目的是从存在特定缺陷的公钥/参数中恢复信息；合理安全参数的 RSA 不能被此项目普遍快速破解。

Python CLI 调度多种 attack 实现并对公钥/私钥/密文做格式处理；部分高级方法依赖 SageMath、外部因子工具或在线服务。固定 README 明确只支持教材式 semiprime modulus，而非 multiprime。

## 输入输出

输入为公钥/参数与可选密文、部分已知信息；输出参数、因子/私钥候选、解密数据、日志与失败说明。能恢复数学参数不代表能正确处理任意 padding 或协议包装。

## 运行依赖与版本

README 要求 Python 3.9+，SageMath 可选但推荐；不同 attack 的依赖需要按实现查证。msieve/yafu/cado-nfs 和在线 FactorDB/Wolfram 是外部项目/服务，不在归档中自动就绪。

## 适用性与限制

算法前提和可承受规模决定是否适用。数字编码、端序、padding 错误可能造成错误明文。外部查询可能泄露密钥/密文标识；--sendtofdb 是写入外部数据动作。

## 原始证据

固定提交：`c107d86e6aa87f029ce77244debb895da20522d1`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/RsaCtfTool/RsaCtfTool/blob/c107d86e6aa87f029ce77244debb895da20522d1/README.md)
- [pyproject.toml](https://github.com/RsaCtfTool/RsaCtfTool/blob/c107d86e6aa87f029ce77244debb895da20522d1/pyproject.toml)

