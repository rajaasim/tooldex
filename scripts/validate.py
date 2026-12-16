#!/usr/bin/env python3
"""Validate registry.json against the Tooldex rules. Stdlib only, no network.

Checks: required fields and types, unique ids, domain/tool/recipe references,
recipe files exist, URLs are https, dates look like dates, generated files are
fresh (via build.py --check), and no ranking/trust fields sneak in.
Usage: python3 scripts/validate.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
INTERFACES = {"cli", "library", "browser", "mcp", "api", "desktop-app", "service"}
BANNED_KEYS = {"trust", "trust_level", "rating", "score", "stars", "rank", "popularity"}
TOOL_KEYS = {"id", "name", "domain", "summary", "intents", "interface", "inputs", "outputs",
             "install", "usage", "url", "license", "constraints", "alternatives",
             "verification", "gotchas", "keywords", "last_checked"}
TOOL_REQUIRED = TOOL_KEYS - {"gotchas", "keywords"}

errors = []


def err(msg):
    errors.append(msg)


def str_list(v):
    return isinstance(v, list) and v and all(isinstance(x, str) and x.strip() for x in v)


def main():
    reg = json.loads((ROOT / "registry.json").read_text())

    def scan_banned(obj, path):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k.lower() in BANNED_KEYS:
                    err(f"{path}: banned ranking/trust key '{k}' (entries state facts, not rankings)")
                scan_banned(v, f"{path}.{k}")
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                scan_banned(v, f"{path}[{i}]")

    scan_banned(reg, "registry")
    if reg.get("name") != "tooldex":
        err("registry.name must be 'tooldex'")
    if not DATE.match(reg.get("updated", "")):
        err("registry.updated must be YYYY-MM-DD")

    domain_ids = set()
    for d in reg.get("domains", []):
        if not ID.match(d.get("id", "")):
            err(f"domain bad id: {d.get('id')!r}")
        if d["id"] in domain_ids:
            err(f"duplicate domain id: {d['id']}")
        domain_ids.add(d["id"])
        if not str_list(d.get("intents")) or len(d.get("summary", "")) < 10:
            err(f"domain {d['id']}: needs summary and intents")

    tool_ids = set()
    for t in reg.get("tools", []):
        tid = t.get("id", "?")
        extra = set(t) - TOOL_KEYS
        if extra:
            err(f"tool {tid}: unknown keys {sorted(extra)}")
        missing = TOOL_REQUIRED - set(t)
        if missing:
            err(f"tool {tid}: missing {sorted(missing)}")
            continue
        if not ID.match(tid):
            err(f"tool bad id: {tid!r}")
        if tid in tool_ids:
            err(f"duplicate tool id: {tid}")
        tool_ids.add(tid)
        if t["domain"] not in domain_ids:
            err(f"tool {tid}: unknown domain {t['domain']}")
        for f in ("intents", "inputs", "outputs", "verification"):
            if not str_list(t[f]):
                err(f"tool {tid}: {f} must be a non-empty string list")
        if not t["interface"] or not set(t["interface"]) <= INTERFACES:
            err(f"tool {tid}: interface must be from {sorted(INTERFACES)}")
        if not t["url"].startswith("https://"):
            err(f"tool {tid}: url must be https")
        if not DATE.match(t["last_checked"]):
            err(f"tool {tid}: last_checked must be YYYY-MM-DD")
        c = t["constraints"]
        if set(c) != {"headless", "gpu", "network", "platforms", "notes"}:
            err(f"tool {tid}: constraints keys wrong")
        elif c["gpu"] not in ("none", "optional", "required") or \
                c["network"] not in ("none", "optional", "required") or \
                not str_list(c["platforms"]):
            err(f"tool {tid}: constraints values wrong")
        if tid in t["alternatives"]:
            err(f"tool {tid}: lists itself as an alternative")

    for d in domain_ids:
        if not any(t["domain"] == d for t in reg["tools"]):
            err(f"domain {d}: no tools (empty domains do not ship)")

    recipe_ids = set()
    for r in reg.get("recipes", []):
        if r["id"] in recipe_ids:
            err(f"duplicate recipe id: {r['id']}")
        recipe_ids.add(r["id"])
        if not (ROOT / "recipes" / f"{r['id']}.md").exists():
            err(f"recipe {r['id']}: recipes/{r['id']}.md missing")
        for tid in r["tools"]:
            if tid not in tool_ids:
                err(f"recipe {r['id']}: unknown tool {tid}")

    # Orphan recipe files not in the registry
    for p in (ROOT / "recipes").glob("*.md"):
        if p.stem not in recipe_ids:
            err(f"recipes/{p.name}: not listed in registry.recipes")

    # Generated files fresh?
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        err(r.stdout.strip() or "generated files stale")

    if errors:
        print(f"INVALID — {len(errors)} problem(s):")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK — {len(reg['tools'])} tools, {len(reg['domains'])} domains, "
          f"{len(reg['recipes'])} recipes, generated files fresh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
