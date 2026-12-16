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
