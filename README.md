# Tooldex

Tooldex is an agent-first router and dictionary for tools, libraries, CLIs, MCP
servers, browser modules, APIs, and recipes, mapping intent, input, and output
to exact usage, constraints, alternatives, and verification checks across
software, creative, media, game, data, web, automation, and asset pipelines,
curated from well-known tools and expanded as new ones are found.

Most tool lists are written for humans browsing and starring. Tooldex is
written for an agent mid-job: it needs to know, cheaply, *which tool, exact
command, what goes in, what comes out, what will bite, and how to check it
worked* — without loading a giant list into context.

## How an agent uses it

1. **Triage** — read [`ROUTER.md`](ROUTER.md) (small on purpose). Match the
   job's intent to one domain, or to a recipe for multi-tool pipelines.
2. **Select** — load only that `domains/<domain>.md`, or query
   [`registry.json`](registry.json) by `inputs` / `outputs` / `interface`.
   Pick by input → output and constraints (headless, GPU, network).
3. **Execute and verify** — run the entry's exact usage, then its **Verify**
   check. An exit code alone is not verification.

## What's inside

| Path | What |
|---|---|
| [`ROUTER.md`](ROUTER.md) | Intent → domain map. The only file an agent always reads. |
| [`registry.json`](registry.json) | Machine-readable single source of truth: every domain, tool, recipe. |
| [`domains/`](domains/) | One generated page per domain: 3D, SVG/image, games, audio, video, browser/web, computer use/desktop & phone control, data, documents, code, infra, AI/ML, diagrams, security. |
| [`recipes/`](recipes/) | Multi-tool pipelines with exact commands and checks at each step. |
| [`schemas/registry.schema.json`](schemas/registry.schema.json) | The entry contract. |
| [`scripts/build.py`](scripts/build.py) | Regenerates `ROUTER.md` + `domains/*.md` from `registry.json`. |
| [`scripts/validate.py`](scripts/validate.py) | Validates the registry, references, and generated freshness. |

## Entry shape

Every tool states facts, not rankings — there are no trust levels, scores, or
stars here. An entry is: intent (when to reach for it), interface
(CLI / library / browser / MCP / API), input → output, install, one exact
usage example, constraints (headless, GPU, network, platforms), gotchas,
alternatives, verification, license, docs, and the date it was last checked.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: edit `registry.json`
only, run `python3 scripts/build.py && python3 scripts/validate.py`, and
every claim in an entry (flags, install, license) must be checkable at the
linked docs.
