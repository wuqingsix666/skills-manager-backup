#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""技能库调度器（薄封装）。

============================ r243 改造 ============================

本文件原来是**第三套**检索实现（另两套是 cx2/skillmap.py 与
.dsh/cxskills/cxskill.ps1），各建各的索引、各写各的打分：

    · search 只做子串匹配，无分词、无同义词、无 IDF
    · 排序的 tie-break 用 -md（文件越大越优先），与「省上下文」的目标相反
    · parse() 先跑单行 `description:` 正则，块标量（`description: >`）拿到的
      值是 ">"，真实描述永远读不到
    · build_index() 只在索引不存在时构建；mtime 字段存了但从不用于失效，
      注释说「mtime 变了自动重建单条」，代码里没有
    · read() 用 errors='replace' —— 误解码时把坏字节换成 U+FFFD 并销毁原文
    · show 只查 active / extra，dsh 层的技能查不到

现在全部委托给 cx2.skillindex（三层索引 + IDF + 同义词 + 真实字节成本 +
增量失效）。本文件保留为**外机兜底**：找不到 cx2 包时走下面的内置实现，
不依赖安装环境。

命令（与 r242 一致，未变）：

    python cxskill.py stats
    python cxskill.py list  [--layer extra]
    python cxskill.py search <关键词> [--n 20]
    python cxskill.py show <slug>
    python cxskill.py enable <slug...>
    python cxskill.py disable <slug...>
    python cxskill.py index --rebuild
"""
from __future__ import annotations

import argparse
import os
import re
import sys

HOME = os.path.expanduser("~")
WB = os.path.join(HOME, ".workbuddy")
ACTIVE = os.path.join(WB, "skills")
EXTRA = os.path.join(WB, "skills-extra")
DSH = os.path.join(HOME, ".dsh", "skills")

#: cx2 包根。本机是 D:/AI/P；外机可能没有，那时 sys.path 里也找不到。
for _p in (os.environ.get("CX2_HOME") or "",
           os.path.join(HOME, ".workbuddy", "chenxi", "src"),
           r"D:/AI/P"):
    if _p and os.path.isdir(os.path.join(_p, "cx2")) and _p not in sys.path:
        sys.path.insert(0, _p)


def _kernel():
    """优先用 cx2.skillindex；不可用时返回 None。"""
    try:
        from cx2 import skillindex as SI          # noqa: WPS433
        return SI
    except Exception:                             # noqa: BLE001 外机无 cx2 包
        return None


# ── 兜底实现（无 cx2 包时） ─────────────────────────────────────────────
def read(p: str) -> str:
    """严格解码。不用 errors='replace' —— 那会把坏字节永久换成 U+FFFD。"""
    try:
        with open(p, "rb") as f:
            raw = f.read()
    except OSError:
        return ""
    for enc in ("utf-8", "utf-8-sig", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return ""


def parse(slug: str, d: str, layer: str) -> dict:
    """解析 frontmatter。**支持块标量**（`description: >` / `|`）。"""
    p = os.path.join(d, "SKILL.md")
    raw = read(p) if os.path.isfile(p) else ""
    name, desc = slug, ""
    m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n", raw, re.S)
    if m:
        fm = m.group(1)
        mm = re.search(r"(?m)^name:[ \t]*(.+?)[ \t]*$", fm)
        if mm:
            name = mm.group(1).strip().strip("\"'")
        dm = re.search(r"(?m)^description:[ \t]*(.*)$", fm)
        if dm:
            val = dm.group(1).strip()
            if val[:1] in (">", "|"):
                buf, lines = [], fm.splitlines()
                try:
                    start = lines.index(dm.group(0))
                except ValueError:
                    start = -1
                if start >= 0:
                    for ln in lines[start + 1:]:
                        if ln.strip() and not ln.startswith((" ", "\t")):
                            break
                        buf.append(ln.strip())
                desc = " ".join(x for x in buf if x)
            else:
                desc = val.strip("\"'")
    return {"slug": slug, "layer": layer, "name": name, "desc": desc,
            "md": len(raw), "head": re.sub(r"\s+", " ", raw[:600]),
            "path": p, "mtime": os.path.getmtime(p) if os.path.isfile(p) else 0}


def scan(layer: str) -> list:
    root = {"active": ACTIVE, "extra": EXTRA, "dsh": DSH}[layer]
    out = []
    if not os.path.isdir(root):
        return out
    for s in sorted(os.listdir(root)):
        d = os.path.join(root, s)
        if not os.path.isdir(d) or s.startswith("."):
            continue
        if not os.path.isfile(os.path.join(d, "SKILL.md")):
            continue
        out.append(parse(s, d, layer))
    return out


def _dirs(root: str) -> int:
    if not os.path.isdir(root):
        return 0
    return sum(1 for s in os.listdir(root)
               if os.path.isdir(os.path.join(root, s))
               and os.path.isfile(os.path.join(root, s, "SKILL.md")))


# ── 命令 ────────────────────────────────────────────────────────────────
def cmd_stats(a) -> int:
    SI = _kernel()
    if SI:
        st = SI.index()["stats"]
        print("三层技能 %d 个" % st["total"])
        print("  活跃层 %d（进 system prompt 的 available_skills）" % st["active"])
        print("  dsh 层 %d（~/.dsh/skills）" % st["dsh"])
        print("  储备层 %d（磁盘全量，按需 read，不必启用）" % st["reserve"])
        return 0
    na, nd, ne = _dirs(ACTIVE), _dirs(DSH), _dirs(EXTRA)
    print("活跃层 %d / dsh %d / 储备 %d（无 cx2 包，走内置扫描）" % (na, nd, ne))
    return 0


def cmd_list(a) -> int:
    SI = _kernel()
    layer = a.layer or "active"
    if SI:
        lay = {"active": "active", "extra": "extra", "dsh": "dsh"}[layer]
        rows = [x for x in SI.index()["items"] if x["layer"] == lay]
        if a.grep:
            k = a.grep.lower()
            rows = [x for x in rows if k in x["slug"].lower()
                    or k in (x.get("desc") or "").lower()]
        for r in rows:
            print("%-44s %s" % (r["slug"][:44], (r.get("desc") or "")[:78]))
        print("--- %d" % len(rows))
        return 0
    rows = scan(layer)
    if a.grep:
        k = a.grep.lower()
        rows = [r for r in rows if k in r["slug"].lower() or k in r["desc"].lower()]
    for r in rows:
        print("%-44s %s" % (r["slug"][:44], r["desc"][:78]))
    print("--- %d" % len(rows))
    return 0


def cmd_search(a) -> int:
    SI = _kernel()
    q = " ".join(a.kw)
    if SI:
        rows = SI.search(q, k=a.n, layer=a.layer if a.layer != "extra" else "extra")
        for r in rows:
            print("%s%-42s %6.2f c=%.2f %s" %
                  ("★ " if r["layer"] == "active" else "  ",
                   r["slug"][:42], r["score"], r["cover"],
                   (r["desc"] or "")[:70]))
        print("--- %d 命中（★ = 已在活跃层）" % len(rows))
        return 0
    rows = scan("active") + scan("dsh") + scan("extra")
    kws = [k.lower() for k in a.kw]
    hits = []
    for r in rows:
        hay = (r["slug"] + " " + r["desc"] + " " + r["head"]).lower()
        score = 0
        for k in kws:
            if k in r["slug"].lower():
                score += 5
            if k in r["desc"].lower():
                score += 3
            if k in hay:
                score += 1
        if score:
            hits.append((score, r))
    hits.sort(key=lambda x: (-x[0], x[1]["slug"]))
    for score, r in hits[: a.n]:
        print("%s%-42s %3d  %s" % ("★ " if r["layer"] == "active" else "  ",
                                   r["slug"][:42], score, r["desc"][:70]))
    print("--- %d 命中（★ = 已在活跃层）" % min(a.n, len(hits)))
    return 0


def cmd_show(a) -> int:
    SI = _kernel()
    if SI:
        p, layer = SI.resolve(a.slug)
        if not p:
            print("没找到:", a.slug)
            return 1
        lines = read(p).splitlines()
        print("# %s  (%s)\n" % (a.slug, layer))
        for l in lines[: a.n]:
            print(l)
        return 0
    for base, lay in ((ACTIVE, "active"), (DSH, "dsh"), (EXTRA, "extra")):
        p = os.path.join(base, a.slug, "SKILL.md")
        if os.path.isfile(p):
            print("# %s  (%s)\n" % (a.slug, lay))
            for l in read(p).splitlines()[: a.n]:
                print(l)
            return 0
    print("没找到:", a.slug)
    return 1


def cmd_enable(a) -> int:
    SI = _kernel()
    if SI:
        from cx2 import skillmap as SM
        ok = 0
        for s in a.slug:
            r = SM.toggle(s, True)
            print("  %s %s" % ("OK" if r.get("ok") else "FAIL",
                               r.get("text") or s))
            ok += 1 if r.get("ok") else 0
        print("启用 %d 个；重启客户端后进 available_skills" % ok)
        return 0
    import shutil
    ok = 0
    for s in a.slug:
        dst = os.path.join(ACTIVE, s)
        if os.path.isdir(dst):
            print("  跳过（已在活跃层）:", s)
            continue
        for base in (EXTRA, DSH):
            src = os.path.join(base, s)
            if not os.path.isdir(src):
                continue
            try:
                os.makedirs(ACTIVE, exist_ok=True)
                shutil.copytree(src, dst)
                ok += 1
                print("  OK %s" % s)
            except OSError as e:
                print("  FAIL %s %s" % (s, e))
            break
        else:
            print("  跳过（三层都没有）:", s)
    print("启用 %d 个" % ok)
    return 0


def cmd_disable(a) -> int:
    SI = _kernel()
    if SI:
        from cx2 import skillmap as SM
        ok = 0
        for s in a.slug:
            r = SM.toggle(s, False)
            print("  %s %s" % ("OK" if r.get("ok") else "FAIL",
                               r.get("text") or s))
            ok += 1 if r.get("ok") else 0
        print("停用 %d 个" % ok)
        return 0
    import shutil
    ok = 0
    for s in a.slug:
        dst = os.path.join(ACTIVE, s)
        if not os.path.isdir(dst):
            print("  跳过（活跃层没有）:", s)
            continue
        if not os.path.isdir(os.path.join(EXTRA, s)):
            try:
                shutil.move(dst, os.path.join(EXTRA, s))
                ok += 1
                print("  MOVED %s（储备层原本没有）" % s)
            except OSError as e:
                print("  FAIL %s %s" % (s, e))
            continue
        try:
            shutil.rmtree(dst)
            ok += 1
            print("  OK %s" % s)
        except OSError as e:
            print("  FAIL %s %s" % (s, e))
    print("停用 %d 个" % ok)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("stats")
    p = sub.add_parser("list")
    p.add_argument("--layer", choices=["active", "extra", "dsh"])
    p.add_argument("--grep", default="")
    p = sub.add_parser("search")
    p.add_argument("kw", nargs="+")
    p.add_argument("--n", type=int, default=20)
    p.add_argument("--layer", default="")
    p = sub.add_parser("show")
    p.add_argument("slug")
    p.add_argument("--n", type=int, default=80)
    p = sub.add_parser("enable")
    p.add_argument("slug", nargs="+")
    p = sub.add_parser("disable")
    p.add_argument("slug", nargs="+")
    p = sub.add_parser("index")
    p.add_argument("--rebuild", action="store_true")

    a = ap.parse_args()
    cmd = a.cmd or "stats"
    if cmd == "index":
        SI = _kernel()
        if SI:
            st = SI.build(force=True)["stats"]
            print("索引重建：%d 条（重读 %d / 复用 %d）"
                  % (st["total"], st["parsed"], st["reused"]))
        else:
            n = _dirs(ACTIVE) + _dirs(DSH) + _dirs(EXTRA)
            print("无 cx2 包，跳过索引（三层目录共 %d 个，实时扫描）" % n)
        return 0
    fn = {"stats": cmd_stats, "list": cmd_list, "search": cmd_search,
          "show": cmd_show, "enable": cmd_enable, "disable": cmd_disable}[cmd]
    return fn(a)


if __name__ == "__main__":
    sys.exit(main())
