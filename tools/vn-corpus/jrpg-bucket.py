#!/usr/bin/env python3
"""Bucket a console decompilation's source into what a NovelVM port can drop.

Usage: jrpg-bucket.py REPO [--json OUT.csv]
Requires tokei on PATH (or TOKEI env var).
"""
import json, os, re, subprocess, sys, collections

TOK = os.environ.get("TOKEI", "tokei")

# ordered: first match wins.  path is repo-relative, lowercased
RULES = [
    # tooling / build / config / disassembly artifacts
    (r"^(tools?|config|asm|drafts?|docs?|tests?|build|include/.*\.h$)/", None),  # handled below
]

SDK = r"""(^|/)(sdk|libs?/(dolphin|gba|psx)|dolphin|rvl_sdk|gba/|libagb|agb|sys/|mtx|gx|dvd|vi|ai|ar|card|pad|dsp|si|exi|base|db|amc|os|os_|libapi|libgpu|libspu|libcd|libgte|libetc|libsnd|libpad|libmcrd|libcard|libmath|libc|psxsdk|eetypes|iop|libgraph|libvu0|libdev|libmcx)(/|\.|$)"""
AUDIO = r"(m4a|mp2k|sappy|axfx|(^|/)ax/|libspu|libsnd|snd_|spu|audio|sound|music|seq|voicegroup|psg)"
RENDER = r"(gx|gs|gpu|ote|rsp|raster|renderer|3d|gfxd|glut|glut|gbi|f3d|rdp|rdp_|sprite|bg|bg3|oam|texture|tmds|vif|vu1)"
LIBC = r"(^|/)(libc|libc_.*|string|strings|stdio|stdlib|math|memcpy|memset|sprintf|printf|qsort|malloc|new|operator|assert|cpplib|cxxabi|runtime|compiler_runtime)\.(c|cpp|h|s)$"
DATA = (r"(^|/)(data|assets?|rodata|graphics|gfx|table|tables|tbl)(/|\.|_)|_data\.|data\.(c|h|s)$|\.inc$"
        r"|\.inc\.c$|_tables?\.c$|_gfx\.c$|_anim[a-z0-9_]*\.c$|enums\.h$|events_udefs")
SCRIPT = r"(script|event|evt|opcode|command|message|msg|dialog|text|font|window|vm|interpreter|battle_message)"
TOOLING = r"^(tools?|config|asm|drafts?|docs?|tests?|build|scripts|assets?/tools|vendor|external|third_party|3rdparty|libs?/(?!dolphin|gba))/"
TOOLING_EXT = r"\.(py|sh|mk|yml|yaml|toml|json|md|ld|txt|cfg|ini|po|pot)$"


def run_tokei(repo):
    out = subprocess.run([TOK, "--output", "json", repo], capture_output=True, text=True).stdout
    d = json.loads(out)
    rows = []
    for lang, v in d.items():
        for r in v.get("reports", []):
            rows.append((r["stats"]["code"], r["name"]))
    return rows


def bucket(rel, code):
    p = rel.lower()
    if re.search(TOOLING_EXT, p) or re.match(r"^(tools?|config|drafts?|docs?|tests?|build|vendor|external|third_party)", p):
        return "tooling"
    if p.endswith(".s") or p.endswith(".asm"):
        # asm: nonmatching decompiled functions, or SDK asm
        return "asm"
    if re.search(r"(^|/)(sdk|dolphin|rvl_sdk|libs/dolphin|libs/gba|libs/psx)(/|$)", p):
        return "sdk"
    if re.search(SDK, p) and not re.search(r"src/(scene|field|system|script)/", p):
        # only treat bare sdk dirs as sdk; avoid swallowing game files named os.c etc.
        if re.match(r"^(src/)?(sdk|dolphin|libs)/", p) or re.match(r"^(src/)?(gx|dvd|vi|ai|ar|card|pad|dsp|si|exi|mtx|base|db|amc|os)/", p):
            return "sdk"
    if re.search(AUDIO, p) and not re.search(SCRIPT, p):
        return "audio"
    if re.search(RENDER, p):
        return "render"
    if re.search(LIBC, p):
        return "libc"
    if re.search(DATA, p):
        return "data"
    if re.search(SCRIPT, p):
        return "script"
    return "gameplay"


def main():
    repo = sys.argv[1]
    rows = run_tokei(repo)
    agg = collections.Counter()
    detail = collections.defaultdict(list)
    for code, name in rows:
        rel = os.path.relpath(name, repo)
        b = bucket(rel, code)
        agg[b] += code
        detail[b].append((code, rel))
    tot = sum(agg.values())
    print(f"=== {repo}  total {tot}")
    for b, c in agg.most_common():
        print(f"  {b:<10}{c:>8}  {100.0*c/tot:5.1f}%")
    engine = agg["script"] + agg["gameplay"]
    drop = tot - engine
    print(f"  -> engine (script+gameplay) {engine}   droppable {drop} ({100.0*drop/tot:.1f}%)")
    if "--detail" in sys.argv:
        for b in ("script", "gameplay"):
            print(f"    {b}:")
            for c, n in sorted(detail[b], reverse=True)[:8]:
                print(f"      {c:>7} {n}")
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        with open(out, "w") as f:
            f.write("repo,bucket,code\n")
            for b, c in agg.most_common():
                f.write(f"{os.path.basename(repo)},{b},{c}\n")


if __name__ == "__main__":
    main()
