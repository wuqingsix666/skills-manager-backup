# YARA 独立分析

## 核心与架构

YARA 通过字符串、hex与条件表达式描述数据特征，并将规则应用于文件/目录/进程。模块可提供PE等结构信息；它是匹配/分类引擎，不独立判定代码意图。

C libyara提供编译/扫描能力，yara/yarac CLI提供运行/预编译，yara-python为独立绑定。固定README建议关注YARA-X；本归档保留经典YARA源码和docs，不声明替代项目或绑定已包含。

## 输入输出

输入为可信规则源与本地文件/目录，可选外部变量/模块数据；输出规则命中、metadata、匹配字符串/偏移及诊断。编译规则有版本与安全约束，不从不可信来源加载二进制规则。

## 运行依赖与版本

需要已构建YARA及配置的模块/库；Python接口另需yara-python。外部rule库、VirusTotal上传服务或YARA-X不由本归档自动提供。

## 适用性与限制

共同字符串、打包/加密和变体会影响误报/漏报；fast scan可能影响所需字符串证据。YARA不自动解压所有archive，进程扫描读取运行内存且需要单独权限。maintenance mode不等于归档，但功能发展方向需说明。

## 原始证据

固定提交：`5e8a8ea41f73e4e24ec91382b7e6a697097b48aa`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/README.md)
- [docs/commandline.rst](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/docs/commandline.rst)
- [cli/yara.c](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/cli/yara.c)

