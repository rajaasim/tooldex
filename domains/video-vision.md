<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Video & Vision

Encoding, frame extraction, OCR-adjacent vision, image understanding pipelines.

**Intents:** extract frames from video; encode/transcode/mux video; detect/track objects in images; compare images visually

| Tool | In → out | Interface |
|---|---|---|
| compresscli (`compresscli`) | video/image file or directory → compressed media | cli |
| gifski (`gifski`) | frame PNGs, video → .gif | cli, library |
| HandBrake (`handbrake`) | video file → transcoded .mp4/.mkv | cli, desktop-app |
| Manim (`manim`) | Python scene → .mp4, .gif | cli, library |
| mpv (`mpv`) | media file/URL → playback, screenshots | cli |
| OBS Studio (`obs-studio`) | screen/camera/mic → recorded video, live stream | desktop-app, api |
| OpenCV (`opencv`) | images, video, camera → annotated images, detections, processed video | library |
| OxiMedia (`oximedia`) | media files/streams/images → transcoded media, vision results | library, cli |
| rembg (`rembg`) | image → transparent PNG, mask | cli, library, api |
| Remotion (`remotion`) | React components, data props → .mp4 video | library, cli, browser |
| Ultralytics YOLO (`ultralytics`) | image/video, model weights → detections JSON, annotated media | cli, library |
| video-rs (`video-rs`) | video file / frames → frames / encoded video | library |
| VLC (`vlc`) | media file/stream → playback, transcoded file | cli, desktop-app |
| yt-dlp (`yt-dlp`) | page URL → media file, subtitles, metadata JSON | cli |

### compresscli (`compresscli`)

Small Rust CLI wrapping FFmpeg (video) and image crate (images): compression presets and batch. Obscure, v0.1.x.

- **Reach for it when:** preset video/image compression from one CLI
- **Interface:** cli
- **In → out:** video/image file or directory → compressed media
- **Install:** `release binary from github.com/amitxd75/compresscli (FFmpeg+FFprobe on PATH for video)`
- **Usage:** `compresscli --help`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Early/obscure; another unrelated JS CompressCLI exists. FFmpeg directly is the dependable path.
- **Alternatives:** ffmpeg, handbrake
- **Verify:** output probes correctly; size/quality vs source recorded
- **License:** MIT · **Docs:** https://github.com/amitxd75/compresscli · checked 2026-12-16

### gifski (`gifski`)

High-quality GIF encoder from frames/video.

- **Reach for it when:** best-quality GIF from frames; convert short clip to GIF
- **Interface:** cli, library
- **In → out:** frame PNGs, video → .gif
- **Install:** `cargo install gifski (or brew install gifski)`
- **Usage:** `gifski -o out.gif frames/*.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg
- **Verify:** GIF frame count/dimensions; file size acceptable
- **License:** AGPL-3.0 (commercial available) · **Docs:** https://gif.ski/ · checked 2026-12-16

### HandBrake (`handbrake`)

Video transcoder with presets; CLI (HandBrakeCLI) for batches.

- **Reach for it when:** transcode video with sane presets; batch-convert a library
- **Interface:** cli, desktop-app
- **In → out:** video file → transcoded .mp4/.mkv
- **Install:** `apt install handbrake-cli`
- **Usage:** `HandBrakeCLI -i in.mkv -o out.mp4 --preset='Fast 1080p30'`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg
- **Verify:** ffprobe output codec/resolution; duration unchanged
- **License:** GPL-2.0 · **Docs:** https://handbrake.fr/ · checked 2026-12-16

### Manim (`manim`)

Math/technical animation engine (3Blue1Brown style) from Python scenes.

- **Reach for it when:** animated math/technical explainers; diagram animation from code
- **Interface:** cli, library
- **In → out:** Python scene → .mp4, .gif
- **Install:** `pip install manim`
- **Usage:** `manim render -qm scene.py MyScene`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Needs ffmpeg + LaTeX for math text.
- **Alternatives:** remotion
- **Verify:** output video duration and a mid-frame screenshot look right
- **License:** MIT · **Docs:** https://www.manim.community/ · checked 2026-12-16

### mpv (`mpv`)

Media player with precise CLI control; frame stepping/screenshots via IPC.

- **Reach for it when:** play/inspect media precisely; scripted playback checks
- **Interface:** cli
- **In → out:** media file/URL → playback, screenshots
- **Install:** `apt install mpv`
- **Usage:** `mpv --no-video --length=5 in.mp4`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** vlc, ffmpeg
- **Verify:** exit code and reported duration match ffprobe
- **License:** GPL-2.0+ / LGPL parts · **Docs:** https://mpv.io/ · checked 2026-12-16

### OBS Studio (`obs-studio`)

Recording/streaming studio: scenes, capture, virtual camera; websocket control.

- **Reach for it when:** record screen/camera; stream with scenes/overlays
- **Interface:** desktop-app, api
- **In → out:** screen/camera/mic → recorded video, live stream
- **Install:** `apt install obs-studio`
- **Usage:** `obs --startrecording`
- **Constraints:** headless no · GPU optional · network none · linux, macos, windows
- **Alternatives:** ffmpeg
- **Verify:** recording file probes with expected resolution/fps/audio
- **License:** GPL-2.0 · **Docs:** https://obsproject.com/ · checked 2026-12-16

### OpenCV (`opencv`)

Computer vision library: image processing, detection, tracking, camera/video I/O.

- **Reach for it when:** detect/track objects or faces; image processing pipeline; read/write video frames
- **Interface:** library
- **In → out:** images, video, camera → annotated images, detections, processed video
- **Install:** `pip install opencv-python`
- **Usage:** `import cv2; img = cv2.imread('in.png'); print(img.shape)`
- **Constraints:** headless n/a · GPU optional · network none · linux, macos, windows
  - opencv-python-headless variant avoids GUI libs on servers.
- **Alternatives:** pillow, ultralytics
- **Verify:** output shape/detections plausible; save annotated frame and view it
- **License:** Apache-2.0 · **Docs:** https://opencv.org/ · checked 2026-12-16

### OxiMedia (`oximedia`)

Pure-Rust multimedia/CV framework claiming FFmpeg+OpenCV scope, royalty-free codecs only. New (v0.2.x), scale claims are the project's own — verify before relying.

- **Reach for it when:** pure-Rust media/CV without FFmpeg C libs; royalty-free codec pipelines (AV1/VP9/Opus)
- **Interface:** library, cli
- **In → out:** media files/streams/images → transcoded media, vision results
- **Install:** `cargo add oximedia`
- **Usage:** `cargo add oximedia`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Patent-encumbered codecs deliberately excluded (no H.264/H.265 coverage implied). Breadth claims unverified.
- **Alternatives:** ffmpeg, opencv, video-rs
- **Verify:** transcode a known clip and ffprobe the result; compare frames
- **License:** Apache-2.0 · **Docs:** https://github.com/cool-japan/oximedia · checked 2026-12-16

### rembg (`rembg`)

Background removal (U2Net etc.): CLI, library, HTTP server, Docker.

- **Reach for it when:** remove image backgrounds; product/sprite cutouts with alpha
- **Interface:** cli, library, api
- **In → out:** image → transparent PNG, mask
- **Install:** `pip install 'rembg[cpu,cli]'`
- **Usage:** `rembg i input.png output.png`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - Model downloads on first run.
- **Alternatives:** opencv
- **Verify:** output has alpha; corners transparent; subject edges viewed
- **License:** MIT · **Docs:** https://github.com/danielgatis/rembg · checked 2026-12-16

### Remotion (`remotion`)

Programmatic video in React; render MP4s from components headlessly.

- **Reach for it when:** generate videos from code/data; personalized/template video at scale
- **Interface:** library, cli, browser
- **In → out:** React components, data props → .mp4 video
- **Install:** `npm i remotion @remotion/cli`
- **Usage:** `npx remotion render src/index.ts MyComp out.mp4`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Rendering uses headless Chrome; license terms depend on company size.
- **Alternatives:** manim, ffmpeg
- **Verify:** ffprobe duration/resolution/fps match composition
- **License:** Remotion License (free for small teams/individuals) · **Docs:** https://www.remotion.dev/ · checked 2026-12-16

### Ultralytics YOLO (`ultralytics`)

Object detection/segmentation/pose models with one-line inference.

- **Reach for it when:** detect objects in images/video; segmentation or pose estimation
- **Interface:** cli, library
- **In → out:** image/video, model weights → detections JSON, annotated media
- **Install:** `pip install ultralytics`
- **Usage:** `yolo detect predict model=yolo11n.pt source=in.jpg`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - AGPL by default — commercial use needs their license. Weights download on first use.
- **Alternatives:** opencv
- **Verify:** detections include expected classes with sane boxes on a known image
- **License:** AGPL-3.0 (commercial license available) · **Docs:** https://docs.ultralytics.com/ · checked 2026-12-16

### video-rs (`video-rs`)

Rust video encode/decode bindings over FFmpeg libraries.

- **Reach for it when:** encode/decode video frames in Rust
- **Interface:** library
- **In → out:** video file / frames → frames / encoded video
- **Install:** `cargo add video-rs`
- **Usage:** `cargo add video-rs`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Needs FFmpeg dev libraries installed to build.
- **Alternatives:** ffmpeg, opencv
- **Verify:** frame count/dimensions match ffprobe
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/oddity-ai/video-rs · checked 2026-12-16

### VLC (`vlc`)

Player + transcoder; headless conversion via cvlc.

- **Reach for it when:** play almost any media; transcode when ffmpeg build lacks a codec
- **Interface:** cli, desktop-app
- **In → out:** media file/stream → playback, transcoded file
- **Install:** `apt install vlc`
- **Usage:** `cvlc -I dummy in.mp4 --sout '#transcode{vcodec=h264}:std{access=file,dst=out.mp4}' vlc://quit`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg, mpv
- **Verify:** output probes correctly with ffprobe
- **License:** GPL-2.0+ · **Docs:** https://www.videolan.org/vlc/ · checked 2026-12-16

### yt-dlp (`yt-dlp`)

Download video/audio from YouTube and many sites; format selection, subtitles.

- **Reach for it when:** download a video/audio you have rights to; extract subtitles/metadata
- **Interface:** cli
- **In → out:** page URL → media file, subtitles, metadata JSON
- **Install:** `pip install yt-dlp`
- **Usage:** `yt-dlp -f 'bv*+ba/b' URL`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Respect site terms and copyright; formats change as sites change — keep updated.
- **Alternatives:** ffmpeg
- **Verify:** downloaded file probes with expected duration/resolution
- **License:** Unlicense (public domain) · **Docs:** https://github.com/yt-dlp/yt-dlp · checked 2026-12-16
