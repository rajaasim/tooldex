# Contributing to Tooldex

Tooldex is read by agents mid-job. Entries must be exact, checkable, and cheap
to load.

## Adding or fixing a tool

1. Edit **`registry.json` only**. `ROUTER.md` and `domains/*.md` are generated.
2. Follow `schemas/registry.schema.json`. Required per tool: `id`, `name`,
   `domain`, `summary`, `intents`, `interface`, `inputs`, `outputs`,
   `install`, `usage`, `url`, `license`, `constraints`, `alternatives`,
   `verification`, `last_checked`.
3. Run:
   ```sh
   python3 scripts/build.py
   python3 scripts/validate.py
   ```
4. Recipes are hand-written in `recipes/<id>.md` and must also be listed in
   `registry.json` under `recipes`, with tool ids in pipeline order.

## Rules

- **Intent first.** `intents` phrased as the agent's goal ("convert SVG to PNG
  without a browser"), not the tool's marketing features.
- **Exact usage.** One runnable command or minimal code sample. No invented
  flags; if you did not check it at the linked docs, do not write it.
- **Facts, not rankings.** No trust levels, scores, stars, or "best tool"
  claims. State interface, I/O, and constraints; the agent decides.
- **Verification is mandatory.** How to prove the output is right (dimensions,
  row count, non-empty file, hash, rendered frame), beyond exit code 0.
- **Constraints honestly.** Headless, GPU, network, platforms, license.
  `null` headless means not applicable (pure library/API).
- **Alternatives by id** when the alternative is in the registry, so agents
  can hop; plain name otherwise.
- **Well-known first.** Prefer tools agents will actually find installed or
  can install in one command. New domains are welcome when a real cluster of
  tools does not fit an existing one — an empty domain does not ship.
- **`last_checked`** is the date you verified install/usage/license at the
  docs. Bump it when you re-verify, not when you merely edit prose.
