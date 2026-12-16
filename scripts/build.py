#!/usr/bin/env python3
"""Generate ROUTER.md and domains/*.md from registry.json (single source of truth).

Usage: python3 scripts/build.py [--check]
--check exits 1 if generated files are stale, without writing.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GEN = "<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->\n"


def yn(v):
    return {True: "yes", False: "no", None: "n/a"}[v]


def tool_md(t):
    c = t["constraints"]
    lines = [
        f"### {t['name']} (`{t['id']}`)",
        "",
        t["summary"],
        "",
        f"- **Reach for it when:** {'; '.join(t['intents'])}",
        f"- **Interface:** {', '.join(t['interface'])}",
        f"- **In → out:** {', '.join(t['inputs'])} → {', '.join(t['outputs'])}",
        f"- **Install:** `{t['install']}`",
        f"- **Usage:** `{t['usage']}`",
        f"- **Constraints:** headless {yn(c['headless'])} · GPU {c['gpu']} · network {c['network']} · {', '.join(c['platforms'])}",
    ]
    for n in c["notes"]:
        lines.append(f"  - {n}")
    if t.get("gotchas"):
        lines.append(f"- **Gotchas:** {'; '.join(t['gotchas'])}")
    if t["alternatives"]:
        lines.append(f"- **Alternatives:** {', '.join(t['alternatives'])}")
    lines.append(f"- **Verify:** {'; '.join(t['verification'])}")
    lines.append(f"- **License:** {t['license']} · **Docs:** {t['url']} · checked {t['last_checked']}")
    lines.append("")
    return "\n".join(lines)


def render(reg):
    files = {}
    by_domain = {}
    for t in reg["tools"]:
        by_domain.setdefault(t["domain"], []).append(t)

    router = [GEN, "# Tooldex Router", "",
              "Agent: start here. Match the job to an intent, load only that domain file,",
              "pick by input → output, run the exact usage, then run its verification.",
              "Machine-readable everything: `registry.json`. Multi-tool jobs: `recipes/`.", "",
              "| If the job is… | Load |", "|---|---|"]
    for d in reg["domains"]:
        router.append(f"| {'; '.join(d['intents'])} | `domains/{d['id']}.md` |")
    router += ["", "## Recipes (multi-tool pipelines)", ""]
    for r in reg["recipes"]:
        router.append(f"- **{r['title']}** — {r['intent']} → `recipes/{r['id']}.md`")
    router += ["", "## Rules", "",
               "- Intent first, tool second. Never load every domain.",
               "- Prefer headless, deterministic, no-network tools when outputs tie.",
               "- An exit code is not verification; use the entry's Verify line.",
               "- Entries state facts (interface, I/O, constraints), not rankings.", ""]
    files["ROUTER.md"] = "\n".join(router)

    for d in reg["domains"]:
        tools = sorted(by_domain.get(d["id"], []), key=lambda t: t["name"].lower())
        body = [GEN, f"# {d['title']}", "", d["summary"], "",
                f"**Intents:** {'; '.join(d['intents'])}", "",
                "| Tool | In → out | Interface |", "|---|---|---|"]
        for t in tools:
            body.append(f"| {t['name']} (`{t['id']}`) "
                        f"| {', '.join(t['inputs'])} → {', '.join(t['outputs'])} | {', '.join(t['interface'])} |")
        body.append("")
        for t in tools:
            body.append(tool_md(t))
        files[f"domains/{d['id']}.md"] = "\n".join(body)
    return files


def main():
    reg = json.loads((ROOT / "registry.json").read_text())
    files = render(reg)
    check = "--check" in sys.argv
    stale = []
    for rel, content in files.items():
        p = ROOT / rel
        if check:
            if not p.exists() or p.read_text() != content:
                stale.append(rel)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content)
    if check and stale:
        print("STALE (run scripts/build.py):", ", ".join(stale))
        return 1
    print(f"{'checked' if check else 'wrote'} {len(files)} generated files, "
          f"{len(reg['tools'])} tools, {len(reg['domains'])} domains, {len(reg['recipes'])} recipes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
