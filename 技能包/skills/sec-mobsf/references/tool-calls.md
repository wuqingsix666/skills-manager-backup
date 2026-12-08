# MobSF：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| POST /api/v1/upload | multipart 样本文件 → 上传元数据/hash | 会保存样本；字段看上传实现 | [源码](evidence/mobsf/MobSF/urls.py) |
| POST /api/v1/scan | form hash → 静态分析结果/任务 | hash 必须已存在；按样本类型分派 | [源码](evidence/mobsf/MobSF/views/api/api_static_analysis.py) |
| POST /api/v1/report_json / download_pdf | form hash → JSON/PDF 报告 | 已有结果消费；需服务 API 鉴权 | [源码](evidence/mobsf/MobSF/views/api/api_static_analysis.py) |
| GET /api/v1/scans / POST /api/v1/scan_logs | 清单/单 hash → 最近样本/分析日志 | 请求方法由各函数 decorator 决定 | [源码](evidence/mobsf/MobSF/views/api/api_static_analysis.py) |
| POST /api/v1/compare | hash1、hash2 → 对比报告 | 两个已存在样本 | [源码](evidence/mobsf/MobSF/views/api/api_static_analysis.py) |
| POST /api/v1/view_source | file、type、hash → 源码视图 | 严格使用服务允许的类型/路径 | [源码](evidence/mobsf/MobSF/views/api/api_static_analysis.py) |
| /api/v1/dynamic/* / /api/v1/frida/* / /api/v1/ios/* | 设备/样本/脚本参数 → 动态状态与证据 | 接口完整保留，但需要设备与明确执行范围 | [源码](evidence/mobsf/MobSF/urls.py) |

## 本地示例

本地离线审阅路由与静态 API：
```sh
python scripts/read_upstream.py read mobsf/MobSF/urls.py --max-chars 18000
python scripts/read_upstream.py read mobsf/MobSF/views/api/api_static_analysis.py --max-chars 18000
```
本包未上传样本、启动动态分析或调用公开在线分析服务。

## 固定源码定位

### mobsf/MobSF/urls.py

- [L92](evidence/mobsf/MobSF/urls.py#L92) / [上游 L92](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L92)：`re_path(r'^api/v1/upload$', api_sz.api_upload),`
- [L93](evidence/mobsf/MobSF/urls.py#L93) / [上游 L93](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L93)：`re_path(r'^api/v1/scan$', api_sz.api_scan),`
- [L95](evidence/mobsf/MobSF/urls.py#L95) / [上游 L95](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L95)：`re_path(r'^api/v1/scan_logs$', api_sz.api_scan_logs),`
- [L98](evidence/mobsf/MobSF/urls.py#L98) / [上游 L98](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L98)：`re_path(r'^api/v1/download_pdf$', api_sz.api_pdf_report),`
- [L99](evidence/mobsf/MobSF/urls.py#L99) / [上游 L99](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L99)：`re_path(r'^api/v1/report_json$', api_sz.api_json_report),`
- [L102](evidence/mobsf/MobSF/urls.py#L102) / [上游 L102](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L102)：`re_path(r'^api/v1/scans$', api_sz.api_recent_scans),`
- [L103](evidence/mobsf/MobSF/urls.py#L103) / [上游 L103](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/urls.py#L103)：`re_path(r'^api/v1/compare$', api_sz.api_compare),`

### mobsf/MobSF/views/api/api_static_analysis.py

- [L41](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L41) / [上游 L41](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L41)：`def api_upload(request):`
- [L50](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L50) / [上游 L50](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L50)：`def api_recent_scans(request):`
- [L62](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L62) / [上游 L62](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L62)：`def api_scan(request):`
- [L64](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L64) / [上游 L64](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L64)：`if 'hash' not in request.POST:`
- [L104](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L104) / [上游 L104](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L104)：`def api_scan_logs(request):`
- [L106](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L106) / [上游 L106](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L106)：`if 'hash' not in request.POST:`
- [L118](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L118) / [上游 L118](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L118)：`def api_tasks(request):`
- [L129](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L129) / [上游 L129](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L129)：`def api_delete_scan(request):`
- [L131](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L131) / [上游 L131](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L131)：`if 'hash' not in request.POST:`
- [L144](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L144) / [上游 L144](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L144)：`def api_pdf_report(request):`
- [L146](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L146) / [上游 L146](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L146)：`if 'hash' not in request.POST:`
- [L172](evidence/mobsf/MobSF/views/api/api_static_analysis.py#L172) / [上游 L172](https://github.com/MobSF/Mobile-Security-Framework-MobSF/blob/7a4785fb3b55949231dd2b5d7df82ccba02a114f/mobsf/MobSF/views/api/api_static_analysis.py#L172)：`def api_json_report(request):`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
