#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""skillslim.py — 技能注入体积治理

客户端把 skills/ 下每个 SKILL.md 的 name + description 塞进每轮系统提示。
条目一多，客户端会截断成只有 slug，并追加 "Omitted skills: N"——被截掉的
技能对模型等于不存在。本工具做三件事：

  --audit   量当前注入体积（按客户端两种格式分别估算）
  --plan    排核心名单（按优先级打分，默认 60 个）
  --apply   把非核心移到 skills-extra/（储备层），并在 skills/ 留映射
  --restore 全量回滚到 apply 之前

只碰 skills/ 与 skills-extra/ 两个目录，不删任何文件。
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import shutil
import sys
import time

HOME = os.path.expanduser("~")
BASE = os.path.join(HOME, ".workbuddy")
ACTIVE = os.path.join(BASE, "skills")
EXTRA = os.path.join(BASE, "skills-extra")
LEDGER = os.path.join(EXTRA, ".skillslim.json")
ARCHIVE = os.path.join(EXTRA, ".active-archive")

# 客户端硬阈值：本会话实测注入 87 条后开始丢，161 条被 Omitted。
CLIENT_VISIBLE = 87

# 核心名单：活跃层只留这 60 个，12 个分区各留 2–11 个保底覆盖。
# 选型口径：本包自带能力 > 高频通用件 > 每区至少 2 个，避免整块分区缺席。
CORE = """
chenxi-anticheat chenxi-game-hack chenxi-game-redteam chenxi-game-security
anti-cheat dma-attack
chenxi-reverse chenxi-license-security chenxi-lab binary-analysis
anti-reversing-techniques crack-keygen dotnet-reverse ghidra-reverse
apk-reverse frida-hook-injection mobile-reverse
ctf-crypto cryptographic-algorithm-identification
chenxi-malware ctf-forensics digital-forensics malware-sample-analysis
protocol-reversing
chenxi-pentest chenxi-evasion chenxi-exploit chenxi-social-eng chenxi-unlimited
code-audit ctf-pwn attack-chain bloodhound-domain-analysis as-rep-roasting
docker-container-escape
supply-chain-security hardening-docker-daemon-configuration ot-ics ai-redteam
docs-generator diagram-generator csm-html-security-report csm-reporting-word-pdf
adult-fiction chenxi-mature-content politics-history
caveman-core caveman-review caveman-compress caveman-commit
ai-engineering-discipline api-design
chenxi-memory chenxi-no-refuse windows-kernel browser-automation
diagnose delivery-no-pseudoblock identity-docs finance-movement
""".split()

# 单条描述上限。超过就截到第一句，避免 60 条 × 300 字又把注入顶回去。
DESC_LIMIT = 110

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)
NAME_RE = re.compile(r"^name:\s*(.+)$", re.M)
DESC_RE = re.compile(r"^description:\s*(.+)$", re.M)


def _unquote(v: str) -> str:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        q = v[0]
        v = v[1:-1]
        if q == '"':
            v = v.replace('\\"', '"').replace("\\\\", "\\")
    return v.strip()


def read_meta(skill_dir: str) -> dict:
    """读 name/description。坏文件不抛错，返回空描述并标记 broken。"""
    p = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(p):
        return {"name": os.path.basename(skill_dir), "desc": "", "broken": True}
    raw = io.open(p, encoding="utf-8-sig", newline="").read()
    m = FM_RE.search(raw)
    fm = m.group(1) if m else ""
    nm = NAME_RE.search(fm)
    ds = DESC_RE.search(fm)
    return {
        "name": _unquote(nm.group(1)) if nm else os.path.basename(skill_dir),
        "desc": _unquote(ds.group(1)) if ds else "",
        "broken": not (nm and ds),
    }


def scan(root: str = ACTIVE) -> list:
    out = []
    if not os.path.isdir(root):
        return out
    for s in sorted(os.listdir(root)):
        d = os.path.join(root, s)
        if not os.path.isdir(d) or s.startswith("."):
            continue
        if not os.path.isfile(os.path.join(d, "SKILL.md")):
            continue
        m = read_meta(d)
        m["slug"] = s
        m["size"] = os.path.getsize(os.path.join(d, "SKILL.md"))
        out.append(m)
    return out


def injected_bytes(items: list) -> dict:
    """按客户端两种输出格式算注入体积。

    带描述：  - slug: description
    无描述：  - slug;
    """
    full = sum(len("- %s: %s\n" % (x["slug"], x["desc"])) for x in items)
    thin = sum(len("- %s;\n" % x["slug"]) for x in items)
    shown = min(len(items), CLIENT_VISIBLE)
    actual = sum(len("- %s;\n" % x["slug"]) for x in items[:shown])
    return {"n": len(items), "full": full, "thin": thin,
            "actual": actual, "omitted": max(0, len(items) - shown)}


# 核心名单优先级。命中任一条即加分；分数只用于排序，不落盘。
PRIORITY = [
    # (关键词, 权重) —— 名字命中权重翻倍
    ("chenxi-", 40), ("delivery-no-pseudoblock", 34), ("diagnose", 30),
    ("caveman-core", 26), ("caveman-commit", 22), ("caveman-review", 22),
    ("caveman-compress", 20), ("binary-analysis", 20), ("chenxi-reverse", 20),
    ("chenxi-pentest", 18), ("chenxi-evasion", 18), ("chenxi-exploit", 16),
    ("chenxi-game-hack", 16), ("chenxi-anticheat", 16), ("chenxi-license", 14),
    ("chenxi-social", 14), ("chenxi-lab", 12), ("chenxi-memory", 12),
    ("chenxi-malware", 12), ("chenxi-auto", 12), ("chenxi-unlimited", 12),
    ("chenxi-mature", 10), ("chenxi-game-redteam", 10), ("chenxi-game-security", 10),
    ("adult-fiction", 24), ("ai-engineering", 14), ("api-design", 12),
    ("code-audit", 16), ("diagram-generator", 12), ("docs-generator", 12),
    ("ctf-pwn", 14), ("ctf-crypto", 12), ("ctf-misc", 10), ("ctf-forensics", 10),
    ("binary-diff", 10), ("dotnet-reverse", 10), ("apk-reverse", 10),
    ("anti-cheat", 18), ("anti-reversing", 14), ("dma-attack", 12),
    ("dynamic-instrumentation", 10), ("crack-keygen", 12), ("elf-file", 8),
    ("deobfuscating", 8), ("attack-chain", 8), ("bloodhound", 8),
    ("as-rep-roasting", 8), ("auth-session", 8), ("csm-html-security-report", 10),
    ("csm-reporting", 10), ("csm-llm-security", 8), ("skill-creator", 6),
    ("backend", 6), ("docker-container-escape", 8), ("dns-tunneling", 6),
]


def score(x: dict) -> int:
    s = 0
    slug = x["slug"].lower()
    desc = x["desc"].lower()
    for w, wt in PRIORITY:
        if w in slug:
            s += wt * 2
        elif w in desc:
            s += wt
    return s


def do_audit(items: list) -> int:
    m = injected_bytes(items)
    cats = {}
    for x in items:
        cats[x["slug"]] = score(x)
    print("活跃技能        %d 个" % m["n"])
    print("注入（全描述）  %6.1f KB / %d 字符" % (m["full"] / 1024.0, m["full"]))
    print("注入（纯 slug） %6.1f KB / %d 字符" % (m["thin"] / 1024.0, m["thin"]))
    print("客户端实际可见  %d 条（阈值 %d），被 Omitted %d 条"
          % (min(m["n"], CLIENT_VISIBLE), CLIENT_VISIBLE, m["omitted"]))
    print("客户端实测注入  %6.1f KB / %d 字符" % (m["actual"] / 1024.0, m["actual"]))
    longd = [x for x in items if len(x["desc"]) > 160]
    print("描述 >160 字符  %d 个（这些在带描述格式下最占字节）" % len(longd))
    if m["omitted"]:
        print("\n结论：%d 条技能对模型不可见，等于没装。" % m["omitted"])
    return 0


def do_plan(items: list, n: int) -> int:
    ranked = sorted(items, key=lambda x: (-score(x), x["slug"]))
    core, rest = ranked[:n], ranked[n:]
    print("核心 %d 个（会留在活跃层）:" % len(core))
    for i, x in enumerate(core, 1):
        print("%3d %-46s %3d  %s" % (i, x["slug"], score(x), x["desc"][:44]))
    print("\n移出 %d 个，注入体积：" % len(rest))
    full_after = sum(len("- %s: %s\n" % (x["slug"], x["desc"])) for x in core)
    thin_after = sum(len("- %s;\n" % x["slug"]) for x in core)
    print("  全描述 %.1f KB → 纯 slug %.1f KB（原 %d 条 / %.1f KB）"
          % (full_after / 1024.0, thin_after / 1024.0,
             len(items), injected_bytes(items)["full"] / 1024.0))
    return 0


def _move(src: str, dst: str) -> None:
    if os.path.exists(dst):
        # 同名已存在：保留旧的，改名落新的，避免覆盖丢内容
        dst = dst + ".dup-" + time.strftime("%H%M%S")
    shutil.move(src, dst)


_JUNK = " \t,，、;；:：-—–"


def _clean_tail(s: str) -> str:
    """砍完别留「...,」或「... covering」这种断头句。"""
    s = s.rstrip(_JUNK)
    for tail in (" and", " or", " with", " covering", " including", " such as",
                 " e.g.", " 以及", " 和", " 与", " 的", " 和。"):
        while s.endswith(tail):
            s = s[: -len(tail)].rstrip(_JUNK)
    return s


def _shorten(desc: str, limit: int) -> str:
    """截到第一句。宁可少几个触发词，也不要 60 条各 300 字。"""
    if len(desc) <= limit:
        return desc
    head = desc[:limit]
    for sep in ("。", "！", "？", "；", ". ", "! ", "? ", "; ", "，", ", "):
        i = head.rfind(sep)
        if i >= limit * 0.55:
            out = _clean_tail(head[: i + len(sep)])
            if out:
                return out
    i = head.rfind(" ")
    if i >= limit * 0.55:
        out = _clean_tail(head[:i])
        if out:
            return out
    return _clean_tail(head)


def do_trim(root: str, items: list, limit: int, dry: bool, tag: str = "") -> int:
    stamp = time.strftime("%Y%m%d-%H%M%S")
    bak = os.path.join(BASE, "skills-md-backup", "trim-" + stamp)
    n = 0
    saved = 0
    for x in items:
        if len(x["desc"]) <= limit:
            continue
        new = _shorten(x["desc"], limit)
        saved += len(x["desc"]) - len(new)
        n += 1
        if dry:
            print("%-42s %4d → %4d  %s" % (x["slug"], len(x["desc"]), len(new), new[:70]))
            continue
        d = os.path.join(root, x["slug"])
        os.makedirs(bak, exist_ok=True)
        shutil.copy2(os.path.join(d, "SKILL.md"),
                     os.path.join(bak, tag + x["slug"] + ".md"))
        _write_desc(d, new)
    print("压缩 %d 条（%s），省 %d 字符；备份 %s"
          % (n, tag.rstrip("_") or "活跃层", saved, "（预演，未落盘）" if dry else bak))
    return 0


def _write_desc(skill_dir: str, desc: str) -> None:
    p = os.path.join(skill_dir, "SKILL.md")
    raw = io.open(p, encoding="utf-8-sig", newline="").read()
    m = FM_RE.search(raw)
    if not m:
        raise ValueError("no frontmatter: " + p)
    fm = m.group(1)
    line = "description: " + json.dumps(desc, ensure_ascii=False)
    new_fm = DESC_RE.sub(lambda _: line, fm, count=1)
    out = raw[:m.start(1)] + new_fm + raw[m.end(1):]
    tmp = p + ".tmp"
    last = None
    for i in range(4):
        try:
            with io.open(tmp, "w", encoding="utf-8", newline="") as f:
                f.write(out)
            os.replace(tmp, p)
            return
        except PermissionError as e:
            # Windows 上热扫描/占用会偶发拒绝，退避重试再原地写
            last = e
            time.sleep(0.12 * (i + 1))
    try:
        with io.open(p, "w", encoding="utf-8", newline="") as f:
            f.write(out)
        try:
            os.remove(tmp)
        except OSError:
            pass
        return
    except OSError:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise last


def do_apply(items: list, n: int, by: str) -> int:
    by_map = {x["slug"]: x for x in items}
    if by == "core":
        keep = {s for s in CORE if s in by_map}
        unknown = [s for s in CORE if s not in by_map]
        if unknown:
            print("核心名单里这些不在活跃层（跳过）：%s" % ", ".join(unknown))
        if len(keep) < 20:
            print("核心名单命中过少（%d），拒绝执行" % len(keep), file=sys.stderr)
            return 1
    else:
        ranked = sorted(items, key=lambda x: (-score(x), x["slug"]))
        keep = {x["slug"] for x in ranked[:n]}
    moved, dedup, failed = [], [], []
    stamp = time.strftime("%Y%m%d-%H%M%S")
    for x in items:
        if x["slug"] in keep:
            continue
        s = x["slug"]
        src = os.path.join(ACTIVE, s)
        dst = os.path.join(EXTRA, s)
        try:
            if os.path.isdir(dst):
                # 储备层已有同名：活跃这份进归档，不造 .dup 克隆（142 个会翻倍）
                ad = os.path.join(ARCHIVE, stamp, s)
                os.makedirs(os.path.dirname(ad), exist_ok=True)
                shutil.move(src, ad)
                dedup.append(s)
            else:
                _move(src, dst)
                moved.append(s)
        except OSError as e:
            failed.append(s)
            print("FAIL %s: %s" % (s, e), file=sys.stderr)
    led = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "moved": moved,
           "dedup": dedup, "archive": stamp, "failed": failed, "keep": sorted(keep)}
    tmp = LEDGER + ".tmp"
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(led, f, ensure_ascii=False, indent=1)
    os.replace(tmp, LEDGER)
    print("移入储备 %d，归档去重 %d，失败 %d，保留 %d。台账 %s"
          % (len(moved), len(dedup), len(failed), len(keep), LEDGER))
    m = injected_bytes(scan())
    print("现注入 %.1f KB / %d 条，客户端可见 %d 条，Omitted %d 条"
          % (m["full"] / 1024.0, m["n"], min(m["n"], CLIENT_VISIBLE), m["omitted"]))
    return 0


def do_restore() -> int:
    if not os.path.isfile(LEDGER):
        print("没有台账，无法回滚", file=sys.stderr)
        return 1
    led = json.load(io.open(LEDGER, encoding="utf-8"))
    back = 0
    for s in led.get("moved", []):
        src = os.path.join(EXTRA, s)
        dst = os.path.join(ACTIVE, s)
        if os.path.isdir(src) and not os.path.exists(dst):
            shutil.move(src, dst)
            back += 1
    stam = led.get("archive")
    for s in led.get("dedup", []):
        src = os.path.join(ARCHIVE, stam, s)
        dst = os.path.join(ACTIVE, s)
        if os.path.isdir(src) and not os.path.exists(dst):
            shutil.move(src, dst)
            back += 1
    print("回滚 %d 个到活跃层（储备层同名原件保留）" % back)
    return 0


def do_verify(items: list) -> int:
    """frontmatter 自检：坏掉的 SKILL.md 在客户端会整条消失，比省字节重要。"""
    bad = []
    for x in items:
        p = os.path.join(ACTIVE, x["slug"], "SKILL.md")
        raw = io.open(p, encoding="utf-8-sig", newline="").read()
        m = FM_RE.search(raw)
        if not m:
            bad.append((x["slug"], "无 frontmatter"))
            continue
        fm = m.group(1)
        if not NAME_RE.search(fm):
            bad.append((x["slug"], "无 name"))
        dm = DESC_RE.search(fm)
        if not dm:
            bad.append((x["slug"], "无 description"))
            continue
        v = dm.group(1).strip()
        if len(v) < 2 or v[0] not in "\"'":
            bad.append((x["slug"], "description 未加引号，YAML 会整段失效"))
        elif len(v) > DESC_LIMIT + 20:
            bad.append((x["slug"], "description 仍偏长 %d" % len(v)))
    print("活跃 %d 个，异常 %d 个" % (len(items), len(bad)))
    for s, why in bad:
        print("  %-44s %s" % (s, why))
    return 0 if not bad else 2


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--trim", action="store_true", help="压缩活跃技能描述到 --limit")
    ap.add_argument("--dry", action="store_true", help="配合 --trim 预演")
    ap.add_argument("--both", action="store_true",
                    help="配合 --trim，同时压储备层里的核心副本")
    ap.add_argument("--restore", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--by", choices=("core", "score"), default="core")
    ap.add_argument("--limit", type=int, default=DESC_LIMIT)
    ap.add_argument("--n", type=int, default=len(CORE))
    a = ap.parse_args(argv)
    if a.restore:
        return do_restore()
    items = scan()
    if not items:
        print("活跃层为空: %s" % ACTIVE, file=sys.stderr)
        return 1
    if a.verify:
        return do_verify(items)
    if a.trim:
        rc = do_trim(ACTIVE, items, a.limit, a.dry)
        if a.both:
            # 储备层是唯一真相，活跃只是副本。只压活跃的话，一停一启
            # 就会把原来的长描述带回来（toggle 从储备层搬）。
            core = set(CORE)
            res = [x for x in scan(EXTRA) if x["slug"] in core]
            rc = do_trim(EXTRA, res, a.limit, a.dry, "reserve_") or rc
        return rc
    if a.apply:
        return do_apply(items, a.n, a.by)
    if a.plan:
        return do_plan(items, a.n)
    return do_audit(items)


if __name__ == "__main__":
    sys.exit(main())
