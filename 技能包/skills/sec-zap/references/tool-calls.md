# ZAP：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| zap.sh -help / zap.bat -help | 无目标 → 启动器帮助 | 启动器名称按发行平台核对 | [源码](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java) |
| -version / -suppinfo | 版本/支持信息 | 报告时脱敏环境路径 | [源码](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java) |
| -session / -newsession | 本地会话文件 | 加载与创建是不同操作，避免覆盖 | [源码](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java) |
| -config / -configfile | key=value / 配置文件路径 | 本地配置；不要关闭 API 认证以求方便 | [源码](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java) |
| -cmd / -daemon | 启动模式 | 源码明确两者不能同时启用 | [源码](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java) |
| CoreAPI view/action/other | 核心 API 名称 + 参数 → 视图/动作/文件响应 | 以 CoreAPI.java 注册定义为准，区分只读与变更 | [源码](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java) |

## 本地示例

已有 ZAP 发行版的帮助入口（按平台选择一条）：
```text
zap.sh -help
zap.bat -help
```
本包不自动启动代理/daemon，也不把核心 API 名称当作已安装扩展的 API。

## 固定源码定位

### zap/src/main/java/org/parosproxy/paros/CommandLine.java

- [L85](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L85) / [上游 L85](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L85)：`public static final String SESSION = "-session";`
- [L86](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L86) / [上游 L86](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L86)：`public static final String NEW_SESSION = "-newsession";`
- [L87](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L87) / [上游 L87](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L87)：`public static final String DAEMON = "-daemon";`
- [L88](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L88) / [上游 L88](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L88)：`public static final String HELP = "-help";`
- [L89](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L89) / [上游 L89](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L89)：`public static final String HELP2 = "-h";`
- [L90](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L90) / [上游 L90](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L90)：`public static final String DIR = "-dir";`
- [L91](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L91) / [上游 L91](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L91)：`public static final String VERSION = "-version";`
- [L96](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L96) / [上游 L96](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L96)：`@Deprecated public static final String PORT = "-port";`
- [L101](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L101) / [上游 L101](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L101)：`@Deprecated public static final String HOST = "-host";`
- [L103](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L103) / [上游 L103](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L103)：`public static final String CMD = "-cmd";`
- [L104](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L104) / [上游 L104](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L104)：`public static final String INSTALL_DIR = "-installdir";`
- [L105](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L105) / [上游 L105](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java#L105)：`public static final String CONFIG = "-config";`

### zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java

- [L275](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L275) / [上游 L275](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L275)：`this.addApiAction(`
- [L282](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L282) / [上游 L282](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L282)：`this.addApiAction(new ApiAction(ACTION_SHUTDOWN));`
- [L283](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L283) / [上游 L283](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L283)：`this.addApiAction(`
- [L288](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L288) / [上游 L288](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L288)：`this.addApiAction(new ApiAction(ACTION_LOAD_SESSION, new String[] {PARAM_SESSION}));`
- [L289](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L289) / [上游 L289](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L289)：`this.addApiAction(`
- [L294](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L294) / [上游 L294](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L294)：`this.addApiAction(`
- [L299](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L299) / [上游 L299](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L299)：`this.addApiAction(new ApiAction(ACTION_CLEAR_EXCLUDED_FROM_PROXY));`
- [L300](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L300) / [上游 L300](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L300)：`this.addApiAction(new ApiAction(ACTION_EXCLUDE_FROM_PROXY, new String[] {PARAM_REGEX}));`
- [L301](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L301) / [上游 L301](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L301)：`this.addApiAction(new ApiAction(ACTION_SET_HOME_DIRECTORY, new String[] {PARAM_DIR}));`
- [L302](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L302) / [上游 L302](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L302)：`this.addApiAction(new ApiAction(ACTION_SET_MODE, new String[] {PARAM_MODE}));`
- [L303](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L303) / [上游 L303](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L303)：`this.addApiAction(deprecatedNetworkApi(new ApiAction(ACTION_GENERATE_ROOT_CA)));`
- [L304](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L304) / [上游 L304](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java#L304)：`this.addApiAction(`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
