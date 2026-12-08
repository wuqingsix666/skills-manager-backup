#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""skills 去重与体检（r226）

判定三档，只对「同一能力被写了两遍」动手：

  A 正文完全一致（去 frontmatter、去空白）—— 直接重复
  B slug 归一后 token 集合完全相等 —— 命名重复（attack / attacks、for- 有无）
  C 薄壳被大件覆盖：正文 < STUB_MAX 且存在同源 slug，对方正文 >= STUB_RATIO 倍 —— 存根

不做的事：族内兄弟（csm-cloud-security 与 csm-cloud-security-aws）、
父索引与子专题（sql-injection 与 sqli-sql-injection）不合并，
token 只是包含关系不算重复——那是同一主题的不同深度，删了就丢内容。

用法：
  python tools/skilldedupe.py --report            列可动项，不动盘
  python tools/skilldedupe.py --apply             归档到 skills-extra/.dup-archive/<ts>/
  python tools/skilldedupe.py --verify            有可动项则退出码 1（给发版门禁用）
  python tools/skilldedupe.py --report --verbose  连族内兄弟一起打出来看
"""
from __future__ import annotations

import argparse
import hashlib
import io
import itertools
import json
import os
import re
import shutil
import sys
import time

BASE = os.path.expanduser(r"~\\.workbuddy")
ACTIVE = os.path.join(BASE, "skills")
EXTRA = os.path.join(BASE, "skills-extra")
ARCHIVE = os.path.join(EXTRA, ".dup-archive")

# 成对保留：同一主题两种写法但内容确实不同（攻/防、方法论/操作手册）
KEEP_BOTH = {
    "conducting-pass-the-ticket-attack", "detecting-pass-the-ticket-attacks",
}

STUB_MAX = 1200     # 低于这个长度视为存根
STUB_RATIO = 3      # 大件至少是存根的 3 倍才算覆盖
# 导入残留的名字尾巴：命中才允许按「覆盖关系」归档，避免把
# network-analysis / email-security 这类正常入口当成重复。
JUNK_TAIL = ("-skill", "-skills", "-copy", "-old", "-new", "-v2", "-pro", "-dup",
             "-bak", "-final", "-test")
BODY_MIN = 400      # 正文不足 400 字符的，连存根都算不上，单独看

STOP = set("a an the for to of in on with and or using via from into at by is are".split())
# 这些前缀是「动作」不是「对象」，去掉后才能对上同一件事
VERB = set("conducting performing testing implementing executing analyzing detecting hunting "
           "building establishing developing applying running using deploying securing auditing "
           "assessing exploiting creating configuring investigating".split())


def walk(root: str) -> dict:
    out = {}
    if not os.path.isdir(root):
        return out
    for d in sorted(os.listdir(root)):
        p = os.path.join(root, d)
        if os.path.isdir(p) and os.path.isfile(os.path.join(p, "SKILL.md")):
            out[d] = p
    return out


def read_body(path: str) -> str:
    t = io.open(os.path.join(path, "SKILL.md"), encoding="utf-8-sig").read()
    return re.sub(r"\A---\r?\n.*?\r?\n---\r?\n?", "", t, flags=re.S)


def tokens(slug: str) -> frozenset:
    t = [x for x in re.split(r"[-_]+", slug.lower()) if x and x not in STOP]
    t = [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in t]
    return frozenset(t)


def core(slug: str) -> frozenset:
    return tokens(slug) - VERB


def body_hash(b: str) -> str:
    return hashlib.sha1(re.sub(r"\s+", " ", b).strip().encode()).hexdigest()


def collect() -> dict:
    a, e = walk(ACTIVE), walk(EXTRA)
    recs = {}
    for k, p in a.items():
        b = read_body(p)
        recs[k] = {"path": p, "layer": "active", "len": len(b), "hash": body_hash(b)}
    for k, p in e.items():
        if k in recs:
            continue
        b = read_body(p)
        recs[k] = {"path": p, "layer": "reserve", "len": len(b), "hash": body_hash(b)}
    return recs


def analyse(recs: dict) -> list:
    """返回 [{kind, keep, drop, why}]，按 kind 排序。"""
    hits = []

    by_hash = {}
    for k, v in recs.items():
        by_hash.setdefault(v["hash"], []).append(k)
    for v in by_hash.values():
        if len(v) > 1:
            v.sort(key=lambda s: (-recs[s]["len"], s))
            for d in v[1:]:
                hits.append({"kind": "A-body", "keep": v[0], "drop": d,
                             "why": "正文与 %s 完全一致" % v[0]})

    by_tok = {}
    for k in recs:
        by_tok.setdefault(core(k), []).append(k)
    for v in by_tok.values():
        if len(v) > 1:
            v.sort(key=lambda s: (-recs[s]["len"], s))
            for d in v[1:]:
                hits.append({"kind": "B-name", "keep": v[0], "drop": d,
                             "why": "slug 归一后与 %s 同集合" % v[0]})

    # 存根规则只对储备层生效，且不看单 token 的名字（c / php / java / html
    # 这类是语言入口，本来就短，删掉等于把入口拆了）。
    for x in recs:
        if recs[x]["layer"] == "active":
            continue
        if len(core(x)) < 2:
            continue
        if recs[x]["len"] >= STUB_MAX:
            continue
        if not x.endswith(JUNK_TAIL):
            continue
        best = None
        for y in recs:
            if y == x:
                continue
            if not (core(x) <= core(y) or core(y) <= core(x)):
                continue
            if recs[y]["len"] <= recs[x]["len"] * STUB_RATIO:
                continue
            if best is None or recs[y]["len"] > recs[best]["len"]:
                best = y
        if best and best not in KEEP_BOTH and x not in KEEP_BOTH:
            hits.append({"kind": "C-stub", "keep": best, "drop": x,
                         "why": "存根 %d 字符，%s 覆盖（%d）"
                                % (recs[x]["len"], best, recs[best]["len"])})

    drops = {}
    for h in hits:
        d = h["drop"]
        if d in KEEP_BOTH or h["keep"] in KEEP_BOTH:
            continue
        if d in drops and drops[d]["kind"] <= h["kind"]:
            continue
        drops[d] = h
    out = sorted(drops.values(), key=lambda h: (h["kind"], recs[h["drop"]]["len"]))
    return out


def do_report(recs: dict, verbose: bool) -> int:
    hits = analyse(recs)
    act = sum(1 for v in recs.values() if v["layer"] == "active")
    print("技能 %d（活跃 %d / 储备 %d）" % (len(recs), act, len(recs) - act))
    if not hits:
        print("可动重复 0 项 —— 每一条都是独立能力。")
        return 0
    tot = 0
    for h in hits:
        d, k = h["drop"], h["keep"]
        tot += recs[d]["len"]
        print("  [%s] %-46s → %-44s  %5d  %s"
              % (h["kind"], d, k, recs[d]["len"], h["why"]))
    print("可动 %d 项，回收 %d 字符" % (len(hits), tot))
    return len(hits)


def do_apply(recs: dict) -> int:
    hits = analyse(recs)
    if not hits:
        print("没有可归档的重复项。")
        return 0
    stamp = time.strftime("%Y%m%d-%H%M%S")
    dest = os.path.join(ARCHIVE, stamp)
    os.makedirs(dest, exist_ok=True)
    moved = []
    for h in hits:
        d = h["drop"]
        if d in KEEP_BOTH or h["keep"] in KEEP_BOTH:
            continue
        if recs[d]["layer"] == "active":
            # 活跃层只做副本搬迁会留下空壳，这里只归档储备层
            print("SKIP %s：在活跃层，先 disable 再归档" % d)
            continue
        src = os.path.join(EXTRA, d)
        if not os.path.isdir(src):
            continue
        try:
            shutil.move(src, os.path.join(dest, d))
            moved.append({"drop": d, "keep": h["keep"], "kind": h["kind"], "why": h["why"]})
        except OSError as exc:
            print("FAIL %s: %s" % (d, exc), file=sys.stderr)
    led = os.path.join(ARCHIVE, "ledger-" + stamp + ".json")
    io.open(led, "w", encoding="utf-8", newline="\n").write(
        json.dumps({"ts": stamp, "moved": moved}, ensure_ascii=False, indent=1))
    print("归档 %d 项 → %s" % (len(moved), dest))
    return 0


def do_verify(recs: dict) -> int:
    hits = analyse(recs)
    if not hits:
        print("PASS dup/clean  0 项可动重复")
        return 0
    print("FAIL dup/clean  %d 项" % len(hits), file=sys.stderr)
    for h in hits[:20]:
        print("  [%s] %s → %s" % (h["kind"], h["drop"], h["keep"]), file=sys.stderr)
    return 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv)
    recs = collect()
    if not recs:
        print("两层的技能目录都读不到：%s" % BASE, file=sys.stderr)
        return 2
    if a.apply:
        return do_apply(recs)
    if a.verify:
        return do_verify(recs)
    return 0 if do_report(recs, a.verbose) == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
