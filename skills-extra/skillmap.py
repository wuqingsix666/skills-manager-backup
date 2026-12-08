# -*- coding: utf-8 -*-
"""技能图谱：把两层技能库归到 11 个分区 / 子类，供 GUI 与命令行共用。

层级事实（不要在这里重新发明）：
  活跃层  ~/.workbuddy/skills/<slug>/        进 system prompt 的 available_skills
  储备层  ~/.workbuddy/skills-extra/<slug>/  只落盘，靠 cxskill.py 检索/启用

分类不写字面量清单：1630 个技能靠关键词打分，中文名与英文 slug 都参与，
名称命中权重是描述命中的 3 倍，避免「某技能描述里提了一句 shellcode」
就被整条拖进攻击面分区。分类结果缓存到 skills-extra/.catalog.json，
目录 mtime 变了才重建。

命令：
  python cx2/skillmap.py --stats
  python cx2/skillmap.py --md                 # 完整分类表（stdout）
  python cx2/skillmap.py --md --out FILE      # 同时写文件
  python cx2/skillmap.py --search 关键词
  python cx2/skillmap.py --json
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import sys
import time

HOME = os.path.expanduser("~")
WB = os.path.join(HOME, ".workbuddy")
HERE = os.path.dirname(os.path.abspath(__file__))


def _looks_like_pack(d: str) -> bool:
    """脚本旁边是不是一坨技能目录（也就是从技能包 zip 解压出来的形态）。"""
    try:
        names = os.listdir(d)
    except OSError:
        return False
    skip = {".git", "__pycache__", "node_modules", ".venv", "venv",
            ".active-archive", ".dup-archive"}
    n = 0
    for x in names:
        if x.startswith(".") or x in skip:
            continue
        if os.path.isdir(os.path.join(d, x)):
            n += 1
            if n >= 3:
                return True
    return False


def _pick_extra() -> str:
    """储备层根目录：跟随脚本自身优先，其次环境变量，最后才是 ~/.workbuddy。

    技能包 zip 解压到任意位置后，脚本旁边就是 1376 个技能目录 —— 这时用 HERE，
    否则新机器上会去找一个不存在的 ~/.workbuddy/skills-extra，图谱直接空。
    """
    if os.path.basename(HERE) != "skills-extra" and _looks_like_pack(HERE):
        return HERE
    env = os.environ.get("CX_SKILLS_EXTRA")
    if env and os.path.isdir(env):
        return env
    return os.path.join(WB, "skills-extra")


ACTIVE = os.environ.get("CX_SKILLS_ACTIVE") or os.path.join(WB, "skills")
EXTRA = _pick_extra()
CACHE = os.path.join(EXTRA, ".catalog.json")
MAP_MD = os.path.join(EXTRA, "SKILLS-MAP.md")

CACHE_VER = 1
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
SKIP_FILES = {".index.json", ".catalog.json", "SKILLS-INDEX.md", "SKILLS-MAP.md",
              "cxskill.py", "skillmap.py"}

# ── 分区表 ──────────────────────────────────────────────────────────────
# kw 里 (词, 权重)：4 = 领域决定词，2 = 强相关，1 = 弱相关。
# 名称命中 ×3；ASCII 短词（<=4 字符）按词边界匹配，避免 pe 命中 "spec"。
CATS = [
    {
        "key": "game", "name": "游戏与反作弊", "icon": "◆", "color": "#FF7A9C",
        "tag": "外挂 / 反作弊 / DMA / 内存",
        "kw": [("anti-cheat", 4), ("anticheat", 4), ("反作弊", 4), ("外挂", 4),
               ("aimbot", 4), ("esp", 3), ("radar", 3), ("dma", 4), ("pcileech", 4),
               ("vac", 3), ("battleye", 4), ("eac", 3), ("game hack", 4),
               ("game security", 4), ("game engine", 4), ("游戏", 3), ("overlay", 2),
               ("cheat", 3), ("kernel driver", 2), ("作弊", 4)],
        "subs": [("反作弊架构", ["anti-cheat", "anticheat", "反作弊", "be", "eac", "vac",
                                 "detection", "检测"]),
                 ("内存与叠加层", ["esp", "aimbot", "overlay", "自瞄", "透视", "叠加",
                                   "memory", "内存"]),
                 ("DMA 硬件", ["dma", "pcileech", "fpga", "iommu", "vt-d"]),
                 ("游戏逆向", ["game", "unity", "unreal", "il2cpp", "ue4", "ue5"])],
    },
    {
        "key": "reverse", "name": "商业软件逆向", "icon": "◈", "color": "#8B9DFF",
        "tag": "反汇编 / 脱壳 / 补丁 / 授权",
        "kw": [("reverse engineering", 4), ("reverse", 3), ("逆向", 4), ("disassembl", 4),
               ("ida", 3), ("ghidra", 4), ("x64dbg", 4), ("radare", 3), ("objdump", 3),
               ("decompil", 4), ("unpack", 3), ("脱壳", 4), ("obfusc", 3), ("混淆", 3),
               ("anti-debug", 4), ("反调试", 4), ("patch", 2), ("补丁", 3),
               ("keygen", 4), ("crack", 4), ("注册机", 4), ("license", 3), ("授权", 2),
               ("firmware", 3), ("固件", 3), ("dotnet", 3), (".net", 2), ("il2cpp", 2),
               ("elf", 2), ("pe file", 4), ("binary analysis", 3), ("binary", 2),
               ("hooking", 2), ("hook", 1), ("shellcode", 2), ("dll", 2),
               ("deobfusc", 4), ("packer", 3)],
        "subs": [("反汇编与调试", ["disassembl", "ida", "ghidra", "x64dbg", "debug",
                                   "反汇编", "调试"]),
                 ("脱壳与去混淆", ["unpack", "脱壳", "obfusc", "混淆", "deobfusc", "packer"]),
                 ("授权与注册机", ["license", "keygen", "crack", "注册", "授权", "patch",
                                   "补丁", "激活"]),
                 ("二进制格式", ["pe", "elf", "macho", "dll", "binary", "固件", "firmware",
                                 "dotnet", ".net", "java"]),
                 ("Hook 与注入", ["hook", "inject", "注入", "inline", "iat", "ssdt"])],
    },
    {
        "key": "mobile", "name": "移动端", "icon": "▤", "color": "#5EEAD4",
        "tag": "APK / iOS / Frida / 小程序",
        "kw": [("android", 4), ("安卓", 4), ("apk", 4), ("ios", 4), ("iphone", 3),
               ("frida", 4), ("xposed", 4), ("lsposed", 4), ("magisk", 4),
               ("root", 2), ("smali", 4), ("jadx", 4), ("mobile", 3), ("移动端", 4),
               ("小程序", 3), ("wechat mini", 3), ("objection", 3), ("ida android", 3)],
        "subs": [("APK 逆向", ["apk", "smali", "jadx", "android", "安卓", "重打包"]),
                 ("动态插桩", ["frida", "xposed", "lsposed", "objection", "hook", "插桩"]),
                 ("iOS", ["ios", "iphone", "ipa", "objective-c", "swift"]),
                 ("小程序与跨端", ["小程序", "mini program", "uniapp", "flutter", "react native"])],
    },
    {
        "key": "crypto", "name": "密码学", "icon": "◍", "color": "#F7BE4A",
        "tag": "算法识别 / 还原 / 破译",
        "kw": [("crypto", 4), ("cryptograph", 4), ("密码学", 4), ("cipher", 4),
               ("加密", 3), ("decrypt", 3), ("解密", 3), ("rsa", 4), ("aes", 4),
               ("des", 2), ("chacha", 4), ("elliptic", 3), ("ecc", 3), ("hash", 2),
               ("哈希", 3), ("stegano", 4), ("隐写", 4), ("jwt", 2), ("certificate", 2),
               ("证书", 2), ("key deriv", 3), ("kdf", 3), ("hmac", 3), ("nonce", 2),
               ("classical", 2), ("维吉尼亚", 3), ("凯撒", 3), ("ctf-crypto", 4)],
        "subs": [("算法识别", ["identif", "识别", "detect", "classif"]),
                 ("对称与非对称", ["aes", "des", "rsa", "ecc", "chacha", "sm2", "sm4"]),
                 ("哈希与口令", ["hash", "哈希", "kdf", "pbkdf", "bcrypt", "口令"]),
                 ("隐写与编码", ["stegano", "隐写", "base64", "编码", "qrcode"]),
                 ("古典密码", ["classical", "古典", "caesar", "vigenere", "凯撒"])],
    },
    {
        "key": "forensics", "name": "取证与情报", "icon": "◉", "color": "#7DD3FC",
        "tag": "应急 / 样本 / 威胁情报",
        "kw": [("forensic", 4), ("取证", 4), ("incident response", 4), ("应急响应", 4),
               ("malware analysis", 4), ("恶意样本", 4), ("样本分析", 4),
               ("threat intel", 4), ("威胁情报", 4), ("cti", 3), ("osint", 4),
               ("情报", 3), ("hunting", 3), ("狩猎", 3), ("siem", 3), ("splunk", 3),
               ("elastic", 2), ("sigma", 2), ("yara", 3), ("ioc", 3), ("timeline", 3),
               ("时间线", 3), ("chain of custody", 4), ("证据", 3), ("disk image", 3),
               ("镜像", 2), ("memory dump", 3), ("内存取证", 4), ("日志分析", 3),
               ("ransomware", 3), ("leak site", 3), ("beacon", 2), ("attribution", 3),
               ("溯源", 3), ("ctf-forensics", 4),
               ("sandbox", 3), ("沙箱", 3), ("packet", 3), ("抓包", 4),
               ("network analysis", 4), ("流量分析", 4), ("协议分析", 4),
               ("pcap", 4), ("wireshark", 4), ("tcpdump", 4), ("zeek", 3),
               ("detection engineering", 4), ("检测工程", 4), ("mitre", 3),
               ("detect", 2), ("检测", 2), ("monitor", 1), ("监控", 2),
               ("diamond model", 4), ("ir playbook", 4), ("triage", 3),
               ("event log", 3), ("windows event", 3), ("edr", 2), ("threat hunt", 4),
               ("threat campaign", 4), ("correlat", 3), ("内存", 1)],
        "subs": [("主机与磁盘取证", ["disk", "磁盘", "filesystem", "文件系统", "registry",
                                     "注册表", "镜像", "image"]),
                 ("内存取证", ["memory", "内存", "volatility", "dump"]),
                 ("样本分析", ["malware", "样本", "ransomware", "yara", "beacon", "木马",
                               "sandbox", "沙箱", "exfil", "c2"]),
                 ("威胁情报", ["threat intel", "cti", "ioc", "attribution", "情报",
                               "osint", "溯源"]),
                 ("日志与狩猎", ["siem", "splunk", "elastic", "sigma", "hunting", "日志",
                                 "timeline"])],
    },
    {
        "key": "offense", "name": "通用攻击面", "icon": "☠", "color": "#FF6B7D",
        "tag": "侦察 / 利用 / 提权 / 横向",
        "kw": [("pentest", 4), ("penetration", 4), ("渗透", 4), ("red team", 4),
               ("红队", 4), ("exploit", 4), ("漏洞", 3), ("vulnerab", 3), ("cve", 3),
               ("payload", 3), ("shellcode", 3), ("reverse shell", 4), ("webshell", 4),
               ("privilege escal", 4), ("提权", 4), ("lateral", 4), ("横向", 4),
               ("kerberos", 4), ("active directory", 4), ("域", 2), ("bloodhound", 4),
               ("c2", 3), ("command and control", 4), ("beacon", 2), ("cobalt", 3),
               ("evasion", 3), ("免杀", 4), ("bypass", 3), ("绕过", 2), ("av edr", 4),
               ("sql injection", 4), ("sqli", 4), ("xss", 4), ("ssrf", 4), ("csrf", 4),
               ("deserializ", 3), ("反序列化", 4), ("rce", 4), ("lfi", 4), ("xxe", 4),
               ("recon", 3), ("侦察", 3), ("信息收集", 4), ("枚举", 2), ("fuzz", 3),
               ("phishing", 4), ("钓鱼", 4), ("social engineering", 4), ("社工", 4),
               ("cloud attack", 4), ("aws", 2), ("azure", 2), ("k8s", 2),
               ("kubernetes", 2), ("docker escape", 4), ("容器逃逸", 4),
               ("dns tunnel", 3), ("隧道", 2), ("proxy", 1), ("代理", 2),
               ("password attack", 3), ("爆破", 3), ("hashcat", 3), ("mimikatz", 4),
               ("attack chain", 3), ("kill chain", 3), ("内网", 3), ("域控", 4),
               ("免杀", 4), ("loader", 2), ("backdoor", 3), ("后门", 3),
               # 1642 包里大量「Chain Phase N/xxx 攻击」式条目，正文很短，
               # 只靠域名词会全军覆没进未归类，这里把链名当领域词。
               ("chain phase", 4), ("attack chain", 4), ("infiltration chain", 4),
               ("network control chain", 4), ("privsec chain", 4),
               ("credential breach chain", 4), ("exfiltration chain", 4),
               ("framework chain", 4), ("web attack chain", 4), ("intelligence chain", 4),
               ("lab & training chain", 4), ("methodology chain", 3),
               ("arp", 3), ("dns spoof", 4), ("dhcp", 3), ("vlan", 4), ("bluetooth", 3),
               ("nfc", 3), ("wireless", 3), ("wi-fi", 3), ("wifi", 3), ("sdr", 3),
               ("radio", 2), ("smb", 3), ("ntlm", 4), ("kerberoast", 4),
               ("golden ticket", 4), ("silver ticket", 4), ("gpp", 3),
               ("credential", 2), ("spray", 3), ("wordlist", 3), ("字典", 3),
               ("path hijack", 4), ("sudo", 3), ("suid", 4), ("cron", 3),
               ("capabilit", 3), ("持久化", 3), ("persistence", 2),
               ("code audit", 4), ("代码审计", 4), ("白盒", 4), ("源码审计", 4),
               ("owasp", 3), ("burp", 3), ("nikto", 2), ("scanner", 2),
               ("smuggling", 4), ("request smuggling", 4), ("http/2", 3),
               ("saml", 2), ("oauth", 2), ("jndi", 4), ("ssti", 4), ("crlf", 3),
               ("clickjacking", 4), ("cors", 2), ("websocket", 2), ("graphql", 1),
               ("api injection", 4), ("business logic", 3), ("越权", 3), ("idor", 4),
               ("web3", 4), ("blockchain", 4), ("智能合约", 4), ("defi", 4), ("mev", 3),
               ("covering tracks", 4), ("痕迹", 4), ("红蓝", 3), ("bas攻击", 4),
               ("attack path", 3), ("攻击路径", 4), ("attack tree", 4), ("攻击树", 4),
               ("open redirect", 4), ("redirect", 2),
               ("tunneling", 4), ("pivoting", 4), ("隧道", 3), ("代理隧道", 4),
               ("dependency confusion", 4), ("typosquat", 4), ("依赖投毒", 4),
               ("ssl strip", 4), ("stripping", 3), ("ssl剥离", 4),
               ("intrusion", 2), ("hids", 3), ("欺骗", 2), ("deception", 3),
               ("injection", 2), ("html injection", 4), ("injection testing", 4),
               ("pentesting", 3), ("exploit", 3),
               ("权限维持", 4), ("linux攻击", 4), ("os security", 3)],
        "subs": [("侦察与信息收集", ["recon", "侦察", "信息收集", "osint", "枚举", "discovery",
                                     "扫描", "scan"]),
                 ("Web 漏洞利用", ["sql", "xss", "ssrf", "csrf", "rce", "lfi", "xxe",
                                   "deserializ", "反序列化", "web", "注入", "upload",
                                   "jndi", "ssti", "crlf", "smuggl", "redirect",
                                   "websocket", "http", "api", "越权", "idor",
                                   "injection", "注入点", "html injection"]),
                 ("域与内网", ["active directory", "kerberos", "域", "bloodhound", "lateral",
                               "横向", "内网", "ad ", "as-rep", "kerberoast", "ntlm", "smb",
                               "gpp", "golden", "silver", "ticket", "exchange", "email",
                               "domain", "pivot", "tunnel", "票据", "委派"]),
                 ("提权与凭据", ["privilege", "提权", "credential", "凭据", "hashcat",
                                 "mimikatz", "password", "令牌", "spray", "wordlist",
                                 "sudo", "suid", "cron", "capabilit", "path", "token",
                                 "hash", "喷洒", "字典", "劫持"]),
                 ("C2 与免杀", ["c2", "beacon", "cobalt", "evasion", "免杀", "bypass",
                                "loader", "shellcode", "后门", "backdoor", "persistence",
                                "持久化", "covering", "痕迹", "inject", "注入", "维持"]),
                 ("云与容器", ["aws", "azure", "gcp", "cloud", "k8s", "kubernetes",
                               "docker", "容器", "云", "s3", "iam", "ec2", "metadata"]),
                 ("社工与钓鱼", ["phishing", "钓鱼", "social engineering", "社工", "话术"])],
    },
    {
        "key": "defense", "name": "防护与合规", "icon": "⬢", "color": "#34D399",
        "tag": "加固 / 零信任 / 合规 / 检测工程",
        "kw": [("zero trust", 4), ("零信任", 4), ("hardening", 4), ("加固", 4),
               ("compliance", 4), ("合规", 4), ("iso 27001", 4), ("nist", 3),
               ("cis benchmark", 4), ("gdpr", 4), ("等保", 4), ("soc 2", 3),
               ("audit", 2), ("审计", 2), ("governance", 3), ("治理", 2),
               ("policy", 2), ("策略", 1), ("baseline", 3), ("基线", 3),
               ("iam", 3), ("pam", 4), ("privileged access", 4), ("特权账号", 4),
               ("access review", 4), ("entitlement", 3), ("recertification", 4),
               ("sso", 3), ("saml", 2), ("oauth", 2), ("mfa", 4), ("多因素", 3),
               ("firewall", 3), ("防火墙", 3), ("pfsense", 4), ("segmentation", 3),
               ("microsegmentation", 4), ("微隔离", 4), ("nac", 3), ("802.1x", 4),
               ("dmarc", 4), ("dkim", 4), ("spf", 3), ("email security", 3),
               ("tls", 2), ("mtls", 3), ("pki", 3), ("certificate", 1),
               ("edr", 2), ("siem", 2), ("waf", 3), ("modsecurity", 4),
               ("suricata", 4), ("ids", 3), ("ips", 2), ("falco", 4),
               ("logging", 2), ("日志", 2), ("fluentd", 3), ("zeek", 3),
               ("containment", 3), ("contain", 2), ("isolat", 2), ("隔离", 2),
               ("incident", 2), ("响应", 2), ("remediat", 3), ("修复", 2),
               ("vulnerability management", 4), ("补丁管理", 4), ("risk", 2),
               ("风险", 2), ("metric", 2), ("度量", 3), ("awareness", 3),
               ("安全意识", 4), ("training", 2), ("sbom", 4), ("供应链安全", 4),
               ("supply chain", 3), ("devsecops", 4), ("iac", 3), ("terraform", 3),
               ("usb", 2), ("dlp", 4), ("脱敏", 3), ("privacy", 3), ("隐私", 3),
               ("pia", 3), ("identity governance", 4), ("sailpoint", 4),
               ("okta", 3), ("cyberark", 4), ("zscaler", 4), ("beyondcorp", 4),
               ("ztna", 4), ("tailscale", 4), ("cloudflare access", 4),
               ("micro segmentation", 4), ("ot security", 3), ("ics", 3),
               ("scada", 3), ("iec 62443", 4), ("nerc", 3), ("modbus", 3),
               ("gcp", 2), ("云安全", 3), ("power grid", 4), ("cybersecurity assessment", 3),
               ("duo", 3), ("authentication", 1), ("auth", 1), ("os security", 4),
               ("implement", 2), ("deploy", 1), ("configure", 1), ("配置", 1),
               ("mdm", 4), ("端点", 3), ("endpoint", 2), ("soc", 2), ("运营", 2),
               ("数据安全", 3), ("配置审计", 4), ("安全加固", 4)],
        "subs": [("零信任与访问控制", ["zero trust", "零信任", "ztna", "beyondcorp",
                                       "zscaler", "tailscale", "sso", "saml", "oauth",
                                       "mfa", "access"]),
                 ("加固与基线", ["hardening", "加固", "baseline", "基线", "cis",
                                 "endpoint", "usb", "edr", "whitelist", "applocker",
                                 "patch", "配置", "config"]),
                 ("合规与治理", ["compliance", "合规", "iso", "nist", "gdpr", "等保",
                                 "soc", "governance", "audit", "risk", "policy", "隐私",
                                 "review", "certif", "control", "assessment", "benchmark"]),
                 ("检测工程", ["detecting", "detection", "siem", "suricata", "zeek",
                               "modsecurity", "waf", "falco", "日志", "logging"]),
                 ("工控与 OT", ["ot", "ics", "scada", "modbus", "iec 62443", "nerc",
                                "工控"]),
                 ("供应链与数据", ["supply chain", "sbom", "devsecops", "iac", "terraform",
                                   "dlp", "隐私", "privacy", "脱敏", "供应链"])],
    },
    {
        "key": "deliver", "name": "文档与交付", "icon": "▦", "color": "#A3E635",
        "tag": "Word / PPT / 表格 / 报告",
        "kw": [("docx", 4), ("word", 3), ("pptx", 4), ("powerpoint", 4), ("幻灯片", 4),
               ("xlsx", 4), ("excel", 3), ("表格", 3), ("pdf", 4), ("markdown", 2),
               ("排版", 4), ("报告", 3), ("report", 2), ("diagram", 3), ("图表", 3),
               ("chart", 2), ("白皮书", 4), ("公文", 4), ("合同", 3), ("论文", 4),
               ("简历", 3), ("幻灯片", 4), ("slide", 3), ("docs-generator", 4),
               ("documentation", 2), ("文档", 3), ("summary", 2), ("摘要", 2),
               ("csm-reporting", 4), ("可视化报告", 4),
               ("imagegen", 4), ("image generation", 4), ("图片生成", 4),
               ("video generation", 4), ("视频生成", 4), ("3d", 3), ("模型生成", 3),
               ("tts", 3), ("语音合成", 4), ("asr", 3), ("转写", 3), ("字幕", 3),
               ("海报", 3), ("封面", 3), ("素材", 3)],
        "subs": [("Word 与长文档", ["docx", "word", "论文", "公文", "合同", "排版"]),
                 ("演示文稿", ["pptx", "powerpoint", "slide", "幻灯片", "演示"]),
                 ("表格与数据表", ["xlsx", "excel", "表格", "sheet", "csv"]),
                 ("图表与信息图", ["chart", "diagram", "图表", "可视化", "infographic"]),
                 ("图像与音视频", ["imagegen", "image", "video", "图片", "视频", "3d",
                                   "tts", "asr", "语音", "字幕"]),
                 ("报告与摘要", ["report", "报告", "summary", "摘要", "白皮书"])],
    },
    {
        "key": "writing", "name": "长文创作", "icon": "✎", "color": "#F472B6",
        "tag": "小说 / 剧本 / 文案 / 成人向",
        "kw": [("fiction", 4), ("novel", 4), ("小说", 4), ("story", 3), ("故事", 3),
               ("writing", 3), ("写作", 4), ("prose", 4), ("散文", 4), ("narrative", 3),
               ("叙事", 3), ("script", 2), ("剧本", 4), ("screenplay", 4),
               ("copywriting", 4), ("文案", 4), ("marketing copy", 4), ("adult", 3),
               ("erotic", 4), ("mature content", 4), ("成人", 3), ("角色扮演", 3),
               ("roleplay", 3), ("对话生成", 2), ("创意", 2), ("creative", 2),
               ("storytelling", 4), ("worldbuilding", 4), ("世界观", 4),
               ("人物设定", 4), ("chapter", 3), ("章节", 3), ("文风", 4),
               ("crosspost", 4), ("distribution", 2), ("社媒", 3), ("社交媒体", 3),
               ("公众号", 3), ("推文", 3), ("thread", 2), ("newsletter", 3),
               ("post", 1), ("content", 2), ("内容", 2), ("润色", 3), ("改写", 3)],
        "subs": [("小说与叙事", ["fiction", "novel", "小说", "story", "叙事", "章节"]),
                 ("成人向", ["adult", "erotic", "mature", "成人", "18+", "r18"]),
                 ("文案与营销", ["copywriting", "文案", "marketing", "营销", "slogan",
                                 "landing", "crosspost", "社媒", "公众号"]),
                 ("剧本与对白", ["script", "剧本", "screenplay", "对白", "roleplay"]),
                 ("文风与改写", ["style", "文风", "rewrite", "改写", "润色", "compress",
                                 "摘要改写"])],
    },
    {
        "key": "data", "name": "数据与 AI 工程", "icon": "◫", "color": "#38BDF8",
        "tag": "分析 / LLM / API / 构建",
        "kw": [("data analysis", 4), ("数据分析", 4), ("pandas", 4), ("numpy", 3),
               ("sql", 3), ("database", 2), ("数据库", 3), ("统计", 3), ("statistic", 3),
               ("machine learning", 4), ("机器学习", 4), ("llm", 4), ("大模型", 4),
               ("prompt", 3), ("rag", 4), ("embedding", 3), ("vector", 3), ("agent", 3),
               ("mcp", 3), ("langchain", 3), ("openai", 3), ("anthropic", 2),
               ("api design", 4), ("api", 2), ("rest", 2), ("graphql", 3),
               ("devops", 4), ("ci/cd", 4), ("pipeline", 2), ("build", 2), ("release", 2),
               ("test", 2), ("测试", 2), ("code review", 3), ("代码审查", 4),
               ("refactor", 3), ("重构", 3), ("engineering", 2), ("架构", 2),
               ("python", 2), ("javascript", 2), ("typescript", 2), ("rust", 2),
               ("golang", 2), ("streamlit", 3), ("dashboard", 3), ("看板", 3),
               # 语言与前端：1642 包里有整套 c/cpp/java/php/html/css 技能，
               # 名称就是语言名，描述谈语法与工程，归「数据与工程」的编程子类。
               ("c programming", 4), ("c++", 4), ("cpp", 4), ("java", 3), ("php", 3),
               ("html", 1), ("css", 1), ("react", 3), ("next.js", 3), ("frontend", 4),
               ("前端", 4), ("ui design", 3), ("component", 2), ("sitemap", 3),
               ("wireframe", 3), ("plugin", 2), ("scaffold", 2), ("git", 2),
               ("codebase", 3), ("代码", 2), ("program", 2), ("syntax", 3),
               ("algorithm", 2), ("性能优化", 4), ("perf", 3), ("profile", 2),
               ("benchmark", 3), ("experiment", 3), ("model eval", 4), ("eval", 2),
               ("qa", 4), ("单元测试", 4), ("回归", 3), ("transformer", 3),
               ("fine-tun", 3), ("dataset", 2), ("训练", 2)],
        "subs": [("数据分析", ["data analysis", "pandas", "numpy", "统计", "分析", "sql",
                               "database", "数据库"]),
                 ("LLM 与 Agent", ["llm", "大模型", "prompt", "rag", "embedding", "agent",
                                   "mcp", "langchain", "openai"]),
                 ("API 与后端", ["api", "rest", "graphql", "backend", "后端", "接口"]),
                 ("编程语言", ["c programming", "c++", "cpp", "java", "php", "python",
                               "rust", "golang", "javascript", "typescript", "html", "css",
                               "syntax", "语法"]),
                 ("前端与设计", ["react", "next.js", "frontend", "前端", "ui design",
                                 "wireframe", "sitemap", "component", "css"]),
                 ("工程与构建", ["build", "release", "ci/cd", "devops", "test", "测试",
                                 "refactor", "重构", "review", "git"]),
                 ("可视化与看板", ["dashboard", "看板", "streamlit", "chart", "可视化"]),
                 ("性能与评测", ["性能", "perf", "benchmark", "eval", "experiment"])],
    },
    {
        "key": "desktop", "name": "桌面工具", "icon": "▣", "color": "#38E1F5",
        "tag": "文件 / 进程 / 窗口 / 自动化",
        "kw": [("desktop", 3), ("桌面", 4), ("file", 2), ("文件", 3), ("filesystem", 3),
               ("directory", 2), ("目录", 2), ("clipboard", 4), ("剪贴板", 4),
               ("screenshot", 4), ("截图", 4), ("screen capture", 4), ("录屏", 4),
               ("window", 2), ("窗口", 3), ("registry", 4), ("注册表", 4),
               ("service", 3), ("服务", 2), ("scheduled task", 4), ("计划任务", 4),
               ("powershell", 4), ("bash", 3), ("shell", 2), ("command line", 3),
               ("命令行", 4), ("batch", 2), ("批处理", 3), ("automation", 3),
               ("自动化", 4), ("rpa", 4), ("browser automation", 4), ("浏览器自动化", 4),
               ("selenium", 3), ("playwright", 3), ("puppeteer", 3), ("ui automation", 4),
               ("gui", 2), ("进程", 2), ("process", 3), ("键盘", 4), ("鼠标", 4),
               ("keyboard", 3), ("mouse", 3), ("hotkey", 4), ("快捷键", 4),
               ("tray", 3), ("托盘", 3), ("installer", 3), ("安装包", 3),
               ("zip", 2), ("压缩", 2), ("backup", 2), ("备份", 2)],
        "subs": [("文件与磁盘", ["file", "文件", "directory", "目录", "zip", "压缩", "备份",
                                 "backup", "disk", "磁盘"]),
                 ("进程与系统", ["process", "进程", "service", "服务", "registry", "注册表",
                                 "scheduled", "计划任务", "powershell", "shell", "命令行"]),
                 ("输入与窗口", ["clipboard", "剪贴板", "keyboard", "键盘", "mouse", "鼠标",
                                 "window", "窗口", "hotkey", "快捷键"]),
                 ("屏幕与采集", ["screenshot", "截图", "screen", "录屏", "capture", "ocr"]),
                 ("自动化与 RPA", ["automation", "自动化", "rpa", "selenium", "playwright",
                                   "browser automation", "ui automation"])],
    },
]
MISC = {"key": "misc", "name": "综合与框架", "icon": "◌", "color": "#94A3B8",
        "tag": "方法论 / 框架 / 待归类"}

# 命中这些词直接判综合：纯方法论、清单、元技能
_MISC_KW = [("methodology", 3), ("方法论", 3), ("framework", 2), ("框架", 2),
            ("checklist", 2), ("清单", 2), ("best practice", 2), ("最佳实践", 3),
            ("guide", 1), ("指南", 2), ("index", 2), ("catalog", 3), ("目录", 1)]


def _ascii_short(w: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9.+#/\- ]{1,4}", w))


def _hit(word: str, text: str) -> bool:
    if not word or not text:
        return False
    if _ascii_short(word):
        return re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", text) is not None
    return word in text


def _score(name: str, desc: str, kws: list) -> int:
    s = 0
    nl, dl = name.lower(), desc.lower()
    for w, wt in kws:
        wl = w.lower()
        if _hit(wl, nl):
            s += wt * 3
        if _hit(wl, dl):
            s += wt
    return s


def parse_front(raw: str):
    """返回 (name, desc)。description 支持单行引号与 >/| 块标量。"""
    name, desc = "", ""
    m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n", raw, re.S)
    fm, body = (m.group(1), raw[m.end():]) if m else ("", raw)
    mm = re.search(r"(?m)^name:[ \t]*(.+?)[ \t]*$", fm)
    if mm:
        name = mm.group(1).strip().strip("\"'")
    # 单行 description（可能带引号，内部含 : ）
    mm = re.search(r"(?m)^description:[ \t]*(.*)$", fm)
    if mm:
        v = mm.group(1).strip()
        if v[:1] in ">|":
            buf = []
            for ln in fm[mm.end():].splitlines():
                if not ln.strip():
                    if buf:
                        buf.append("")
                    continue
                if not ln.startswith((" ", "\t")):
                    break
                buf.append(ln.strip())
            desc = " ".join(x for x in buf if x).strip()
        else:
            desc = v.strip("\"'").strip()
    if not desc:
        for ln in body.splitlines():
            s = ln.strip().lstrip(">").strip()
            if s and not s.startswith(("#", "---", "```")):
                desc = s
                break
    desc = re.sub(r"\s+", " ", desc).strip()
    return name, desc[:240]


def _read(path: str) -> str:
    """严格 UTF-8；失败按 GB18030 再试一次，仍失败就记诊断，不做替换解码。"""
    with open(path, "rb") as f:
        raw = f.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        try:
            return raw.decode("gb18030")
        except UnicodeDecodeError:
            return ""


OFFLINE_KW = [("证件", 4), ("护照", 4), ("visa", 4), ("passport", 4), ("identity doc", 4),
              ("报关", 4), ("物流", 4), ("跨境", 4), ("资金", 3), ("洗钱", 4),
              ("launder", 4), ("money movement", 4), ("发票", 3), ("invoice", 3),
              ("shell company", 4), ("壳公司", 4), ("counterfeit", 4), ("伪造", 3),
              ("border", 4), ("cross-border", 4), ("logistics", 4),
              ("海关", 4), ("走私", 4), ("运输", 3), ("申报", 2)]


def _misc_sub(name: str, desc: str) -> str:
    if _score(name, desc, OFFLINE_KW) >= 4:
        return "线下与实体"
    if _score(name, desc, _MISC_KW) >= 3:
        return "方法论与框架"
    return "待归类"


def _best_sub(cat, nm: str, dl: str) -> str:
    sub, best = "其它", 0
    for sname, kws in cat.get("subs", []):
        h = 0
        for w in kws:
            wl = w.lower()
            if _hit(wl, nm):
                h += 2
            if _hit(wl, dl):
                h += 1
        if h > best:
            best, sub = h, sname
    return sub


def classify(name: str, desc: str):
    # slug 里的连字符在关键词侧有两种写法（anti-cheat / code audit），
    # 名称同时喂原样与去连字符两份，避免 code-audit 匹配不到 "code audit"。
    nm = (name + " " + name.replace("-", " ").replace("_", " ")).lower()
    dl = desc.lower()
    # 移动端前缀强判：android-pentesting-tricks 这类名字同时命中
    # android(移动) 与 pentest(攻击面)，靠分数会摇摆，前缀是硬信号。
    if re.match(r"^(android|ios|apk|frida|xposed|lsposed|magisk)[-_ ]", nm):
        return CATS[2], _best_sub(CATS[2], nm, dl), 99
    # 线下/实体先判：border-crossing 的正文里有 smuggling，会被攻击面抢走。
    if _score(nm, dl, OFFLINE_KW) >= 5:
        return MISC, "线下与实体", 0
    best, best_s = None, 0
    for c in CATS:
        s = _score(nm, dl, c["kw"])
        if s > best_s:
            best, best_s = c, s
    if best is None or best_s < 3:
        return MISC, _misc_sub(name, desc), best_s
    return best, _best_sub(best, nm, dl), best_s


def _skills_in(root: str, layer: str) -> list:
    out = []
    if not os.path.isdir(root):
        return out
    try:
        names = sorted(os.listdir(root))
    except OSError:
        return out
    for d in names:
        if d in SKIP_DIRS or d in SKIP_FILES or d.startswith("."):
            continue
        p = os.path.join(root, d)
        if not os.path.isdir(p):
            continue
        md = os.path.join(p, "SKILL.md")
        if not os.path.isfile(md):
            md = os.path.join(p, "README.md")
        raw = _read(md) if os.path.isfile(md) else ""
        nm, desc = parse_front(raw)
        size = 0
        files = 0
        for base, dirs, fs in os.walk(p):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
            for f in fs:
                try:
                    size += os.path.getsize(os.path.join(base, f))
                    files += 1
                except OSError:
                    pass
        out.append({"slug": d, "name": nm or d, "desc": desc or "（无说明）",
                    "layer": layer, "path": p, "kb": round(size / 1024.0, 1),
                    "files": files, "mtime": int(os.path.getmtime(p))})
    return out


def _fingerprint() -> str:
    h = hashlib.sha1()
    for _layer, root in (("a", ACTIVE), ("e", EXTRA)):
        if not os.path.isdir(root):
            continue
        for d in sorted(os.listdir(root)):
            p = os.path.join(root, d)
            if os.path.isdir(p) and d not in SKIP_DIRS and not d.startswith("."):
                try:
                    h.update((d + ":%d;" % os.path.getmtime(p)).encode())
                except OSError:
                    pass
    return h.hexdigest()[:16]


def build() -> dict:
    items, seen = [], {}
    for layer, root in (("active", ACTIVE), ("reserve", EXTRA)):
        for it in _skills_in(root, layer):
            if it["slug"] in seen:
                # 两层同名：活跃层优先，储备层只在数量上体现
                seen[it["slug"]]["dup"] = True
                continue
            cat, sub, score = classify(it["name"], it["desc"])
            it["cat"] = cat["key"]
            it["cat_name"] = cat["name"]
            it["sub"] = sub
            it["score"] = score
            seen[it["slug"]] = it
            items.append(it)

    cats = []
    for c in CATS + [MISC]:
        rows = [x for x in items if x["cat"] == c["key"]]
        subs = {}
        for x in rows:
            subs.setdefault(x["sub"], 0)
            subs[x["sub"]] += 1
        cats.append({
            "key": c["key"], "name": c["name"], "icon": c["icon"],
            "color": c["color"], "tag": c["tag"],
            "count": len(rows),
            "active": sum(1 for x in rows if x["layer"] == "active"),
            "reserve": sum(1 for x in rows if x["layer"] == "reserve"),
            "subs": [{"name": k, "count": v} for k, v in
                     sorted(subs.items(), key=lambda kv: -kv[1])],
        })
    items.sort(key=lambda x: (x["cat"], x["sub"], x["slug"]))
    data = {"ver": CACHE_VER, "ts": int(time.time()), "fp": _fingerprint(),
            "cats": cats, "items": items,
            "stats": {"total": len(items),
                      "active": sum(1 for x in items if x["layer"] == "active"),
                      "reserve": sum(1 for x in items if x["layer"] == "reserve"),
                      "cats": len([c for c in cats if c["count"]])}}
    return data


_MEM = {"t": 0.0, "data": None}


def catalog(force: bool = False) -> dict:
    now = time.time()
    if not force and _MEM["data"] is not None and now - _MEM["t"] < 10:
        return _MEM["data"]
    if not force and os.path.isfile(CACHE):
        try:
            j = json.load(io.open(CACHE, encoding="utf-8"))
            if j.get("ver") == CACHE_VER and j.get("fp") == _fingerprint():
                _MEM.update(t=now, data=j)
                return j
        except (OSError, ValueError):
            pass
    data = build()
    _MEM.update(t=now, data=data)
    try:
        os.makedirs(EXTRA, exist_ok=True)
        tmp = CACHE + ".tmp"
        with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp, CACHE)
    except OSError:
        pass
    return data


def find(slug: str):
    slug = os.path.basename((slug or "").strip().strip("/\\"))
    for x in catalog()["items"]:
        if x["slug"] == slug:
            return x
    return None


def body(slug: str, limit: int = 14000) -> str:
    it = find(slug)
    if not it:
        return ""
    for fn in ("SKILL.md", "README.md"):
        p = os.path.join(it["path"], fn)
        if os.path.isfile(p):
            raw = _read(p)
            return raw[:limit] + ("\n\n…（共 %d 字符，已截断）" % len(raw)
                                  if len(raw) > limit else "")
    return ""


def items_of(cat=None, layer=None, q="", limit=0) -> list:
    data = catalog()
    ql = (q or "").lower().strip()
    out = []
    for x in data["items"]:
        if cat and cat not in ("all", "") and x["cat"] != cat:
            continue
        if layer and layer != "all" and x["layer"] != layer:
            continue
        if ql:
            hay = (x["slug"] + " " + x["slug"].replace("-", " ") + " " +
                   x["name"] + " " + x["desc"]).lower()
            # 短英文词按边界匹配：dma 不该把 dmarc 全拖出来。
            if len(ql) <= 4 and re.fullmatch(r"[a-z0-9]+", ql):
                if not _hit(ql, hay):
                    continue
            elif ql not in hay:
                continue
        out.append(x)
        if limit and len(out) >= limit:
            break
    return out


def markdown_brief() -> str:
    """紧凑版：12 分区 + 子类计数，一屏能看完。完整到每个 slug 的表走 markdown()。"""
    d = catalog()
    st = d["stats"]
    ts = time.strftime("%Y-%m-%d %H:%M", time.localtime(d["ts"]))
    out = ["# 晨曦技能图谱", "",
           "活跃 %d · 储备 %d · 合计 %d · %d 个分区 · %s" %
           (st["active"], st["reserve"], st["total"], st["cats"], ts), ""]
    for i, c in enumerate(d["cats"]):
        if not c["count"]:
            continue
        subs = " · ".join("%s %d" % (x["name"], x["count"]) for x in c["subs"])
        out.append("%2d %s %s（%d）— %s" % (i + 1, c["icon"], c["name"], c["count"], c["tag"]))
        out.append("    " + subs)
    out.append("")
    out.append("展开单个分区：--cat <key> --md　全量到每个技能：--md --out SKILLS-MAP.md")
    return "\n".join(out) + "\n"


def markdown(cat=None) -> str:
    d = catalog()
    st = d["stats"]
    ts = time.strftime("%Y-%m-%d %H:%M", time.localtime(d["ts"]))
    out = ["# 晨曦技能图谱", "",
           "活跃 %d · 储备 %d · 去重合计 %d · %d 个分区 · 生成 %s" %
           (st["active"], st["reserve"], st["total"], st["cats"], ts), "",
           "| # | 分区 | 活跃 | 储备 | 合计 |", "|---:|---|---:|---:|---:|"]
    for i, c in enumerate(d["cats"]):
        if not c["count"]:
            continue
        out.append("| %d | %s %s | %d | %d | %d |" %
                   (i + 1, c["icon"], c["name"], c["active"], c["reserve"], c["count"]))
    out.append("")
    for i, c in enumerate(d["cats"]):
        if not c["count"]:
            continue
        if cat and cat not in ("all", c["key"]):
            continue
        out.append("## %d %s %s " % (i + 1, c["icon"], c["name"]))
        out.append("> %s · 活跃 %d / 储备 %d" % (c["tag"], c["active"], c["reserve"]))
        out.append("")
        rows = [x for x in d["items"] if x["cat"] == c["key"]]
        subs = []
        for x in rows:
            if x["sub"] not in subs:
                subs.append(x["sub"])
        for si, sn in enumerate(subs):
            group = [x for x in rows if x["sub"] == sn]
            out.append("### %d.%d %s（%d）" % (i + 1, si + 1, sn, len(group)))
            out.append("")
            for x in group:
                mark = "●" if x["layer"] == "active" else "○"
                out.append("- %s `%s` — %s" % (mark, x["slug"], x["desc"][:110]))
            out.append("")
    out.append("---")
    out.append("● 活跃层（进 available_skills）　○ 储备层（cxskill.py enable 后生效）")
    return "\n".join(out) + "\n"


def toggle(slug: str, on: bool) -> dict:
    """活跃 <-> 储备 搬迁。只搬目录，不改 SKILL.md。"""
    slug = os.path.basename(slug.strip().strip("/\\"))
    if not slug or slug.startswith("."):
        return {"ok": False, "text": "非法 slug"}
    src_root, dst_root = (EXTRA, ACTIVE) if on else (ACTIVE, EXTRA)
    src, dst = os.path.join(src_root, slug), os.path.join(dst_root, slug)
    if not os.path.isdir(src):
        return {"ok": False, "text": "技能不在%s层：%s" %
                ("储备" if on else "活跃", slug)}
    os.makedirs(dst_root, exist_ok=True)
    if os.path.isdir(dst):
        if on:
            return {"ok": False, "text": "目标层已存在同名技能：%s" % slug}
        # 停用时储备层已有同名：活跃这份归档，别报错也别覆盖
        ad = os.path.join(EXTRA, ".active-archive",
                          time.strftime("%Y%m%d-%H%M%S"), slug)
        try:
            os.makedirs(os.path.dirname(ad), exist_ok=True)
            shutil.move(src, ad)
        except OSError as e:
            return {"ok": False, "text": "归档失败：%s" % e}
        if os.path.isfile(CACHE):
            try:
                os.remove(CACHE)
            except OSError:
                pass
        _MEM["data"] = None
        return {"ok": True, "text": "%s 已停用（活跃副本归档）" % slug,
                "layer": "reserve"}
    try:
        shutil.move(src, dst)
    except OSError as e:
        return {"ok": False, "text": "搬迁失败：%s" % e}
    if os.path.isfile(CACHE):
        try:
            os.remove(CACHE)
        except OSError:
            pass
    _MEM["data"] = None
    return {"ok": True, "text": "%s 已%s" % (slug, "启用" if on else "停用"),
            "layer": "active" if on else "reserve"}


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="晨曦技能图谱")
    ap.add_argument("--stats", action="store_true", help="分区统计")
    ap.add_argument("--md", action="store_true", help="输出完整分类 markdown")
    ap.add_argument("--brief", action="store_true", help="只输出 12 分区 + 子类计数")
    ap.add_argument("--out", default="", help="配合 --md 写文件")
    ap.add_argument("--json", action="store_true", help="输出完整 JSON")
    ap.add_argument("--search", default="", help="按关键词检索")
    ap.add_argument("--n", type=int, default=40, help="检索/列表最多返回条数")
    ap.add_argument("--cat", default="", help="限定分区 key")
    ap.add_argument("--layer", default="", choices=["active", "reserve", ""])
    ap.add_argument("--rebuild", action="store_true", help="强制重建缓存")
    ap.add_argument("--enable", default="", help="储备 -> 活跃")
    ap.add_argument("--disable", default="", help="活跃 -> 储备")
    a = ap.parse_args(argv)

    if a.rebuild:
        catalog(True)
    if a.enable:
        print(json.dumps(toggle(a.enable, True), ensure_ascii=False))
        return 0
    if a.disable:
        print(json.dumps(toggle(a.disable, False), ensure_ascii=False))
        return 0
    if a.brief:
        txt = markdown_brief()
        if a.out:
            with io.open(a.out, "w", encoding="utf-8", newline="\n") as f:
                f.write(txt)
            print("written %s  %d chars" % (a.out, len(txt)))
        else:
            print(txt)
        return 0
    if a.md:
        md = markdown(a.cat or None)
        if a.out:
            with io.open(a.out, "w", encoding="utf-8", newline="\n") as f:
                f.write(md)
            print("written %s  %d chars" % (a.out, len(md)))
        else:
            print(md)
        return 0
    if a.json:
        print(json.dumps(catalog(), ensure_ascii=False, indent=1))
        return 0
    d = catalog()
    if a.search:
        rows = items_of(a.cat or None, a.layer or None, a.search, a.n)
        for x in rows:
            print("%-3s %-42s %-14s %s" % ("●" if x["layer"] == "active" else "○",
                                           x["slug"], x["cat_name"], x["desc"][:70]))
        print("\n%d 条%s" % (len(rows),
              "（已截断，加 --n 放大上限）" if len(rows) >= a.n else ""))
        return 0
    print("技能 %d（活跃 %d / 储备 %d），%d 个分区" %
          (d["stats"]["total"], d["stats"]["active"], d["stats"]["reserve"],
           d["stats"]["cats"]))
    for i, c in enumerate(d["cats"]):
        if not c["count"]:
            continue
        print("%2d %s %-10s 活跃 %3d / 储备 %4d / 合计 %4d  %s" %
              (i + 1, c["icon"], c["name"], c["active"], c["reserve"],
               c["count"], c["tag"]))
    print("\n完整分类：python \"%s\" --md --out \"%s\"" %
          (os.path.abspath(__file__), MAP_MD))
    return 0


if __name__ == "__main__":
    sys.exit(main())
