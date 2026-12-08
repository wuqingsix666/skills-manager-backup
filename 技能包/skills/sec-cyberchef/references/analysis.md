# CyberChef 独立分析

## 核心与架构

CyberChef 是按 recipe 串联 operation 的数据处理应用。输入、输出、operations、recipe 四个区域支持可复现转换链；大量编解码、压缩、解析、哈希与已知密钥加解密操作共享数据类型体系。

Web UI 与操作执行核心分离，可在浏览器本地运行，也有 Node API/npm 方式。源代码构建用 Node 和 npm/Grunt 工具；配方可保存/分享，deep link 能携带输入，属于数据泄露需要注意的具体机制。

## 输入输出

输入为文本/文件/字节及 recipe 参数；输出为转换后文本、二进制、表格或保存文件。保存配方不必携带真实输入；URL fragment/recipe 分享应检查是否包含敏感内容。

## 运行依赖与版本

固定 README 指 Node v24 开发支持、测试 v26；发布的离线 Web 包可以脱离 Node 运行。Docker、npm 依赖、官方 Wiki 和 Node API 文档不一定包含在源码归档。

## 适用性与限制

自动编码探测可能误判；字符集、Base64 变体、换行与 padding 影响结果。浏览器文件支持和性能受机器限制；长链和解压可能大量耗内存。CyberChef 不是密码强度保证工具。

## 原始证据

固定提交：`609951ac13967da6d497e0600c922f56bfd0b7af`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/README.md)
- [SECURITY.md](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/SECURITY.md)
- [package.json](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/package.json)

