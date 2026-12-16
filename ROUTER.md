<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Tooldex Router

Agent: start here. Match the job to an intent, load only that domain file,
pick by input → output, run the exact usage, then run its verification.
Machine-readable everything: `registry.json`. Multi-tool jobs: `recipes/`.

| If the job is… | Load |
|---|---|
| build or edit a 3D model in code; render 3D frames/sprites headlessly; convert mesh formats; CAD / parametric parts | `domains/3d-spatial.md` |
| create or optimize SVG; SVG to PNG or PNG to SVG; resize/crop/convert images; icons and sprite assets | `domains/svg-2d-image.md` |
| build a game or game logic headlessly; physics / pathfinding simulation; sprite sheets and atlases; tilemaps and levels | `domains/game-dev.md` |
| transcribe speech; text to speech; convert/trim/mix audio; generate sound effects or music | `domains/audio-speech.md` |
| extract frames from video; encode/transcode/mux video; detect/track objects in images; compare images visually | `domains/video-vision.md` |
| drive a real browser; scrape or extract web data; call an HTTP API; screenshot or PDF a page | `domains/browser-web.md` |
| let an agent operate a desktop or native app; control a browser with an AI agent (not just selectors); screenshot/inspect the screen for an agent; automate keyboard/mouse/window actions; voice-control a computer; let an agent operate an Android phone or its apps | `domains/computer-use.md` |
| query CSV/Parquet/JSON with SQL; reshape JSON/YAML in a pipeline; read/write spreadsheets; convert geospatial files | `domains/data.md` |
| extract text/tables from PDF; OCR a scan; convert Markdown/DOCX/HTML/EPUB; generate a PDF/report | `domains/documents.md` |
| search a codebase; lint/format/typecheck; run tests; build or package an app | `domains/code-dev.md` |
| containerize or run services; CI/CD pipeline; deploy or provision a server; automate shell/file tasks | `domains/infra-automation.md` |
| run a model locally; embeddings / semantic search; vector database; fine-tune or evaluate a model | `domains/ai-ml.md` |
| chart data; diagram from text/code; graph layout; map visualization | `domains/diagrams-charts.md` |
| scan for leaked secrets; audit dependencies; hash passwords / encrypt; check TLS or headers | `domains/security.md` |

## Recipes (multi-tool pipelines)

- **Procedural 3D to 2D sprite sheet** — Model in 3D code, render fixed angles, pack frames into a game atlas. → `recipes/procedural-3d-to-sprite-sheet.md`
- **PNG logo to clean SVG** — Trace flat-color raster logo to optimized SVG and verify by rendering back. → `recipes/png-logo-to-clean-svg.md`
- **SVG to PNG set at exact sizes** — Deterministic icon/favicon PNGs at exact pixel sizes without a browser. → `recipes/svg-to-png-set.md`
- **Video to frames for vision inspection** — Extract frames an agent can look at, mapped back to timestamps. → `recipes/video-to-vision-frames.md`
- **Scanned PDF to searchable text** — OCR a scan into a searchable PDF, then extract and spot-check text. → `recipes/scanned-pdf-to-searchable-text.md`
- **Web page to structured data** — Cheapest extraction that works: static parse, browser if JS, crawler at scale. → `recipes/web-page-to-structured-data.md`
- **CSV to chart / report numbers** — Query tabular data with SQL, verify totals, then chart the result. → `recipes/csv-to-chart.md`
- **Audio to transcript, then clip by time** — Local transcription with timestamps, then cut the segment that matters. → `recipes/audio-transcribe-and-clip.md`

## Rules

- Intent first, tool second. Never load every domain.
- Prefer headless, deterministic, no-network tools when outputs tie.
- An exit code is not verification; use the entry's Verify line.
- Entries state facts (interface, I/O, constraints), not rankings.
