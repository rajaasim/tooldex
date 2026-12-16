# Probe log

Entries are checked against reality, not just docs. This log records live
probes: what was run, where, and what it proved. It is evidence, not a ranking.

## 2026-12-16 — package-existence probe (Ubuntu 24.04 VPS)

Method: on a real Ubuntu 24.04 server, checked every install claim that names
a package, without installing anything into the shared box:

- **apt candidates** (`apt-cache policy`): blender, openscad, assimp-utils,
  imagemagick (v6 — `convert`/`identify`, no `magick` binary), potrace,
  ffmpeg, sox, espeak-ng, audacity, tiled, libbox2d-dev, sqlite3, postgresql,
  redis-server, gdal-bin, qgis, poppler-utils, tesseract-ocr, ocrmypdf,
  pandoc, libreoffice, texlive-latex-recommended, ripgrep, fd-find, gh,
  podman, ansible, nginx, caddy, wireguard, rsync, graphviz, plantuml, age,
  gnupg, mkcert, handbrake-cli, inkscape, gimp, krita, obs-studio, vlc, mpv,
  libvips-tools — all have install candidates.
  No apt candidate (entries correctly point elsewhere): godot (download),
  resvg (cargo/brew), svgo (npm), duckdb (installer/pip).
- **npm** (`npm view <pkg> version`): three, @babylonjs/core,
  @gltf-transform/cli, svgo, sculta-3d (0.4.7), @playwright/mcp, playwright,
  puppeteer, cheerio, phaser, pixi.js, tone, howler, sharp, vite, vitest,
  eslint, prettier, @biomejs/biome, @mermaid-js/mermaid-cli, vega-cli,
  lucide, leaflet, maplibre-gl, echarts, plotly.js-dist — all exist.
- **pip** (`pip index versions`): trimesh, cadquery, pillow, scrapy,
  beautifulsoup4, httpx, requests, duckdb, pandas, polars, openpyxl,
  pymupdf, pdfplumber, ocrmypdf, easyocr, faster-whisper, vosk, piper-tts,
  edge-tts, librosa, opencv-python, ultralytics, rembg, yt-dlp,
  openai-whisper, ruff, pytest, ansible, semgrep, matplotlib, plotly,
  sentence-transformers, faiss-cpu, chromadb, langchain, llama-index,
  diffusers, argon2-cffi, vtracer — all exist.
- **crates.io API**: resvg, vtracer-cli, oxipng, cavif, image, bevy,
  rapier2d/3d, parry2d/3d, lyon, fyrox, avian2d/3d, rerecast,
  texture_packer, rodio, symphonia, hound, fundsp, whisper-rs, video-rs,
  spider, animsmith + animsmith-core (0.14.0), truck-modeling, nat3d-core
  (0.2.3), oximedia (0.2.1), gltf-viewer, svgcleaner — all exist.
- **Already on that box and version-checked:** git, gh, docker, jq, curl,
  wget, gpg, openssl, node 22, python 3.12.

Not probed: GUI tools' behaviour, model downloads, GPU paths, and exact
flags beyond the documented examples. Those stay marked in entry notes where
unverified.

## 2026-12-17 — computer-use batch probe (Ubuntu 24.04 VPS)

Method: repository metadata via GitHub API on the VPS (license, archived
flag, last push, description) for every candidate, plus package-existence
checks, without installing anything into the shared box:

- **Repos verified:** walidboulanouar/freefall (MIT), browser-use (MIT),
  stagehand (MIT), skyvern (AGPL-3.0), vercel-labs/agent-browser and
  agent-desktop (Apache-2.0), trycua/cua (MIT root, mixed components),
  simular-ai/Agent-S (Apache-2.0), microsoft/UFO (MIT),
  microsoft/OmniParser (mixed weight licenses), bytedance/UI-TARS-desktop
  (Apache-2.0, **archived** — flagged in entry), pyautogui/pywinauto
  (BSD-3), AutoHotkey (GPL-2.0), Hammerspoon (MIT), xdotool (BSD-3),
  RaiMan/SikuliX1 (MIT, **archived** — flagged), appium (Apache-2.0),
  FlaUI (MIT), CursorTouch/Windows-MCP (MIT), steipete/Peekaboo (MIT),
  ChromeDevTools/chrome-devtools-mcp (BSD-3), microsoft/playwright-mcp
  (Apache-2.0), serenadeai/serenade (Apache-2.0, stale since 2024 —
  flagged), ideasman42/nerd-dictation (GPL-3.0), OpenAdaptAI/OpenAdapt
  (MIT). Talon is closed-source free-to-use (entry says so).
- **npm** (`npm view <pkg> version`): agent-browser 0.45.1,
  agent-desktop 1.4.1, @browserbasehq/stagehand 4.5.0,
  chrome-devtools-mcp 1.16.0, @playwright/mcp 0.0.87, appium 4.1.0,
  @steipete/peekaboo 4.9.12 — all exist.
- **pip** (`pip index versions`): browser-use 1.0.12, skyvern 1.0.58,
  stagehand 4.5.0, pyautogui 0.9.54, pywinauto 0.6.9, cua 0.31.22,
  cua-computer 0.5.19, gui-agents 0.1.3, windows-mcp 0.8.5 — all exist.
- **apt candidates:** xdotool, ydotool, wmctrl, scrot, maim, grim — all
  have install candidates on Ubuntu 24.04.
- **Install commands** for browser-use, stagehand, skyvern, Windows-MCP,
  Peekaboo and Playwright MCP were read from each repo README via the
  GitHub API, not guessed.

Not probed: actually driving a desktop (the VPS is headless; macOS/Windows
tools cannot run there), GUI behaviour, and model quality. Entries mark
permission and supervision requirements instead.

## 2026-12-17 — phone-control batch probe (Ubuntu 24.04 VPS)

Method: repository metadata and README/reference docs via GitHub API on the
VPS, plus PyPI package check, without installing anything into the shared box:

- **Repos verified:** RikkaApps/Shizuku (Apache-2.0, latest release v13.6.0
  APK asset, not archived), Azure99/androidctl (GPL-3.0, README install/
  pairing/commands read verbatim), kilolonion/agent-vscreen (MIT, latest
  stable v2.0.5 APK + SHA256SUMS assets, not archived; `vscreen` command
  names read from docs/REFERENCE.md).
- **pip / PyPI:** androidctl 0.5.0 exists (requires Python >=3.12; PyPI
  license field empty, license taken from the repo: GPL-3.0-or-later).
- **Requirements read from docs:** Shizuku Android 7.0+ (wireless-debugging
  start Android 11+); AndroidCtl phone Android 14+ with Shizuku via ADB/
  wireless debugging, root mode unsupported; Agent-VScreen Android 11+ arm64
  via Shizuku/fork or root, local listener 127.0.0.1:18765, Tailscale for
  private remote.

Not probed: actually driving a phone (no Android device on the VPS; Shizuku
pairing, gateway sessions and the virtual display need the user's phone).
Entries state pairing, reboot-restart and token-safety requirements instead.
