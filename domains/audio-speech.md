<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Audio & Speech

TTS, STT, audio decoding, editing, synthesis.

**Intents:** transcribe speech; text to speech; convert/trim/mix audio; generate sound effects or music

| Tool | In → out | Interface |
|---|---|---|
| Audacity (`audacity`) | audio files → edited audio | desktop-app |
| Coqui TTS (`coqui-tts`) | text, speaker sample (cloning) → .wav speech | library, cli |
| edge-tts (`edge-tts`) | text → .mp3 speech, .srt subtitles | cli, library |
| eSpeak NG (`espeak-ng`) | text → .wav speech, phonemes | cli, library |
| faster-whisper (`faster-whisper`) | audio file, model name → segments with timestamps | library |
| FFmpeg (`ffmpeg`) | .mp3, .wav, .mp4, most media → converted media, metadata | cli |
| FunDSP (`fundsp`) | DSP graph code → audio samples, .wav | library |
| hound (`hound`) | .wav / samples → samples / .wav | library |
| Howler.js (`howler`) | audio files/URLs → browser playback | library, browser |
| librosa (`librosa`) | .wav, .mp3 → feature arrays, plots | library |
| OpenAI Whisper (reference) (`openai-whisper`) | audio/video file → transcript txt/srt/vtt/json | cli, library |
| Piper (`piper`) | text, voice model → .wav speech | cli, library |
| qwen3_tts_rs (`qwen3-tts-rs`) | text + speaker/language, reference audio (cloning) → .wav 24kHz | cli, library, api |
| rodio (`rodio`) | audio files/streams → speaker playback | library |
| SoX (`sox`) | .wav, .mp3 → processed audio, spectrogram PNG | cli |
| Symphonia (`symphonia`) | audio file → PCM samples + metadata | library |
| Tone.js (`tonejs`) | JS notes/params → WebAudio output, recorded WAV via MediaRecorder | library, browser |
| Vosk (`vosk`) | audio stream, model dir → transcript JSON | library, cli |
| whisper-rs (`whisper-rs`) | .wav 16kHz + ggml model → transcript segments | library |
| whisper.cpp (`whisper-cpp`) | .wav 16kHz, model file → transcript text, .srt subtitles | cli, library |

### Audacity (`audacity`)

Audio editor; GUI-first, macros/batch for simple automation.

- **Reach for it when:** manual audio editing/cleanup; batch macro on many files
- **Interface:** desktop-app
- **In → out:** audio files → edited audio
- **Install:** `apt install audacity`
- **Usage:** `audacity (GUI); macros via Tools > Macros`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg, sox
- **Verify:** exported file duration/levels checked with ffprobe/ffmpeg volumedetect
- **License:** GPL-3.0 · **Docs:** https://www.audacityteam.org/ · checked 2026-12-16

### Coqui TTS (`coqui-tts`)

Neural TTS toolkit incl. voice cloning models (XTTS); GPU helps.

- **Reach for it when:** high-quality/cloned voice TTS; TTS experiments in Python
- **Interface:** library, cli
- **In → out:** text, speaker sample (cloning) → .wav speech
- **Install:** `pip install TTS`
- **Usage:** `tts --text 'Hello.' --out_path out.wav`
- **Constraints:** headless n/a · GPU optional · network optional · linux, macos, windows
  - Model licenses vary and some are non-commercial — check before shipping.
- **Alternatives:** piper
- **Verify:** transcribe output back and compare words
- **License:** MPL-2.0 (models vary) · **Docs:** https://github.com/coqui-ai/TTS · checked 2026-12-16

### edge-tts (`edge-tts`)

Neural TTS via Microsoft Edge service: high-quality voices, subtitles, no local model. Unofficial client, network required.

- **Reach for it when:** good TTS voices with zero local setup; TTS with subtitle timings
- **Interface:** cli, library
- **In → out:** text → .mp3 speech, .srt subtitles
- **Install:** `pip install edge-tts`
- **Usage:** `edge-tts --text 'Hello world' --write-media hello.mp3 --write-subtitles hello.srt`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Unofficial service client: ToS/rate limits/availability can change. Offline alternative: Piper.
- **Alternatives:** piper
- **Verify:** MP3 duration plausible; subtitle timings cover the audio
- **License:** GPL-3.0 · **Docs:** https://github.com/rany2/edge-tts · checked 2026-12-16

### eSpeak NG (`espeak-ng`)

Tiny formant TTS; robotic but instant, multilingual, great for tests/accessibility fallback.

- **Reach for it when:** instant offline TTS anywhere; pronunciation/phoneme checks
- **Interface:** cli, library
- **In → out:** text → .wav speech, phonemes
- **Install:** `apt install espeak-ng`
- **Usage:** `espeak-ng -w out.wav 'Hello world'`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** piper
- **Verify:** WAV non-silent (ffmpeg volumedetect max_volume)
- **License:** GPL-3.0 · **Docs:** https://github.com/espeak-ng/espeak-ng · checked 2026-12-16

### faster-whisper (`faster-whisper`)

Whisper transcription in Python via CTranslate2; fast, word timestamps, VAD.

- **Reach for it when:** transcribe in a Python pipeline; word-level timestamps
- **Interface:** library
- **In → out:** audio file, model name → segments with timestamps
- **Install:** `pip install faster-whisper`
- **Usage:** `from faster_whisper import WhisperModel; m = WhisperModel('base'); list(m.transcribe('in.mp3')[0])`
- **Constraints:** headless n/a · GPU optional · network optional · linux, macos, windows
  - Downloads model on first use.
- **Alternatives:** whisper-cpp, vosk
- **Verify:** segments cover the audio duration; spot-check words vs audio
- **License:** MIT · **Docs:** https://github.com/SYSTRAN/faster-whisper · checked 2026-12-16

### FFmpeg (`ffmpeg`)

Audio/video conversion, trimming, mixing, filters, probing (ffprobe). The default reach.

- **Reach for it when:** convert/trim/mix audio; extract audio from video; probe media metadata
- **Interface:** cli
- **In → out:** .mp3, .wav, .mp4, most media → converted media, metadata
- **Install:** `apt install ffmpeg`
- **Usage:** `ffmpeg -i in.mp3 -ss 10 -to 25 clip.mp3`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Also the video domain's main tool; codec support depends on build.
- **Alternatives:** sox, audacity
- **Verify:** ffprobe output duration/codec match intent
- **License:** LGPL-2.1+ (build-dependent) · **Docs:** https://ffmpeg.org/ · checked 2026-12-16

### FunDSP (`fundsp`)

Rust DSP/synthesis library: oscillators, filters, effects graphs, WAV rendering.

- **Reach for it when:** synthesize sounds/effects in Rust; procedural game audio
- **Interface:** library
- **In → out:** DSP graph code → audio samples, .wav
- **Install:** `cargo add fundsp`
- **Usage:** `cargo add fundsp`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** tonejs, sox
- **Verify:** rendered WAV non-silent; spectrum/duration as designed
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/SamiPerttu/fundsp · checked 2026-12-16

### hound (`hound`)

Rust WAV encode/decode library; simple and dependable.

- **Reach for it when:** read/write WAV in Rust; dump generated audio to WAV
- **Interface:** library
- **In → out:** .wav / samples → samples / .wav
- **Install:** `cargo add hound`
- **Usage:** `cargo add hound`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** symphonia
- **Verify:** written WAV reopens; spec (rate/channels/bits) matches
- **License:** Apache-2.0 · **Docs:** https://github.com/ruuda/hound · checked 2026-12-16

### Howler.js (`howler`)

Browser audio playback library: sprites, spatial audio, format fallback.

- **Reach for it when:** play sound effects/music in web game; audio sprites
- **Interface:** library, browser
- **In → out:** audio files/URLs → browser playback
- **Install:** `npm i howler`
- **Usage:** `import { Howl } from 'howler'; new Howl({ src: ['hit.mp3'] }).play()`
- **Constraints:** headless yes · GPU none · network optional · browser
- **Alternatives:** tonejs
- **Verify:** sound loads (onload) and plays without console errors
- **License:** MIT · **Docs:** https://howlerjs.com/ · checked 2026-12-16

### librosa (`librosa`)

Python audio analysis: spectrograms, tempo, pitch, MFCC features.

- **Reach for it when:** analyze audio features in Python; spectrogram/mel features for ML
- **Interface:** library
- **In → out:** .wav, .mp3 → feature arrays, plots
- **Install:** `pip install librosa`
- **Usage:** `import librosa; y, sr = librosa.load('in.wav')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** torchaudio
- **Verify:** sample rate/duration match file; feature shapes as expected
- **License:** ISC · **Docs:** https://librosa.org/ · checked 2026-12-16

### OpenAI Whisper (reference) (`openai-whisper`)

Reference Whisper STT implementation: many languages, translation, word timestamps.

- **Reach for it when:** reference-quality transcription; speech translation to English
- **Interface:** cli, library
- **In → out:** audio/video file → transcript txt/srt/vtt/json
- **Install:** `pip install -U openai-whisper (needs ffmpeg)`
- **Usage:** `whisper audio.mp3 --model turbo`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - Model download first run; large models slow on CPU — faster-whisper/whisper.cpp usually better for production.
- **Alternatives:** faster-whisper, whisper-cpp
- **Verify:** spot-check known phrase and timestamps
- **License:** MIT · **Docs:** https://github.com/openai/whisper · checked 2026-12-16

### Piper (`piper`)

Fast local neural text-to-speech; many voices, runs on CPU/Raspberry Pi.

- **Reach for it when:** offline text to speech; voice lines for app/game without cloud
- **Interface:** cli, library
- **In → out:** text, voice model → .wav speech
- **Install:** `pip install piper-tts (plus a voice .onnx)`
- **Usage:** `echo 'Hello.' | piper -m en_US-lessac-medium.onnx -f out.wav`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Voice licenses vary by voice — check the voice card before shipping.
- **Alternatives:** espeak-ng, coqui-tts
- **Verify:** WAV duration plausible for text length; listen or transcribe back
- **License:** MIT (voices vary) · **Docs:** https://github.com/rhasspy/piper · checked 2026-12-16

### qwen3_tts_rs (`qwen3-tts-rs`)

Rust inference for Qwen3-TTS (second-state): CLI, voice cloning, OpenAI-compatible API server; libtorch or MLX backends. Obscure/new; separate candle-based projects share similar names.

- **Reach for it when:** local Qwen3 text-to-speech in Rust; voice cloning TTS offline
- **Interface:** cli, library, api
- **In → out:** text + speaker/language, reference audio (cloning) → .wav 24kHz
- **Install:** `build from github.com/second-state/qwen3_tts_rs (installer script in README)`
- **Usage:** `./tts models/Qwen3-TTS-12Hz-0.6B-CustomVoice 'Hello world' Vivian english`
- **Constraints:** headless yes · GPU optional · network optional · linux, macos, windows
  - Multi-GB model weights; libtorch backend needs matching libtorch. License unverified — check before shipping.
- **Alternatives:** piper, coqui-tts
- **Verify:** transcribe output WAV back and compare words; speaker/language as set
- **License:** Check repo (not verified) · **Docs:** https://docs.rs/crate/qwen3-tts-rs/latest · checked 2026-12-16

### rodio (`rodio`)

Rust audio playback library (cpal-based): decode and play sounds.

- **Reach for it when:** play audio from a Rust app/game
- **Interface:** library
- **In → out:** audio files/streams → speaker playback
- **Install:** `cargo add rodio`
- **Usage:** `cargo add rodio`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
  - Needs an audio device/backend; headless servers may have none.
- **Alternatives:** symphonia
- **Verify:** plays on target device; decode errors surfaced, not silent
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/RustAudio/rodio · checked 2026-12-16

### SoX (`sox`)

Command-line audio processing: effects, spectrograms, format conversion.

- **Reach for it when:** audio effects/filters in a script; generate test tones/noise; spectrogram image
- **Interface:** cli
- **In → out:** .wav, .mp3 → processed audio, spectrogram PNG
- **Install:** `apt install sox`
- **Usage:** `sox in.wav out.wav trim 10 15`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg
- **Verify:** soxi output duration/rate match intent
- **License:** GPL-2.0+ / LGPL parts · **Docs:** https://sox.sourceforge.net/ · checked 2026-12-16

### Symphonia (`symphonia`)

Pure-Rust audio decoding: MP3/FLAC/WAV/OGG/M4A demux+decode.

- **Reach for it when:** decode audio formats in Rust without C libs
- **Interface:** library
- **In → out:** audio file → PCM samples + metadata
- **Install:** `cargo add symphonia`
- **Usage:** `cargo add symphonia`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** ffmpeg, rodio
- **Verify:** decoded duration/sample rate match ffprobe
- **License:** MPL-2.0 · **Docs:** https://github.com/pdeljanov/Symphonia · checked 2026-12-16

### Tone.js (`tonejs`)

Browser WebAudio framework: synths, effects, sequencing, invented UI sounds.

- **Reach for it when:** synthesized sounds/music in browser; game UI blips without audio files
- **Interface:** library, browser
- **In → out:** JS notes/params → WebAudio output, recorded WAV via MediaRecorder
- **Install:** `npm i tone`
- **Usage:** `import * as Tone from 'tone'; new Tone.Synth().toDestination().triggerAttackRelease('C4','8n')`
- **Constraints:** headless yes · GPU none · network none · browser
  - AudioContext needs a user gesture before sound in browsers.
- **Alternatives:** howler
- **Verify:** analyser/recording shows non-silent output at expected pitch
- **License:** MIT · **Docs:** https://tonejs.github.io/ · checked 2026-12-16

### Vosk (`vosk`)

Offline speech recognition toolkit; small models, many languages, streaming.

- **Reach for it when:** offline/streaming STT on weak hardware; non-English local transcription
- **Interface:** library, cli
- **In → out:** audio stream, model dir → transcript JSON
- **Install:** `pip install vosk`
- **Usage:** `python -m vosk.transcriber -i in.wav -o out.txt`
- **Constraints:** headless n/a · GPU none · network optional · linux, macos, windows
- **Alternatives:** whisper-cpp
- **Verify:** transcript spot-check; confidence/words present
- **License:** Apache-2.0 · **Docs:** https://alphacephei.com/vosk/ · checked 2026-12-16

### whisper-rs (`whisper-rs`)

Rust bindings to whisper.cpp: local STT inside Rust apps.

- **Reach for it when:** speech-to-text inside a Rust app
- **Interface:** library
- **In → out:** .wav 16kHz + ggml model → transcript segments
- **Install:** `cargo add whisper-rs`
- **Usage:** `cargo add whisper-rs`
- **Constraints:** headless n/a · GPU optional · network none · linux, macos, windows
  - Builds whisper.cpp natively; model file downloaded separately.
- **Alternatives:** whisper-cpp, faster-whisper
- **Verify:** known phrase transcribes correctly
- **License:** Unlicense · **Docs:** https://codeberg.org/tazz4843/whisper-rs · checked 2026-12-16

### whisper.cpp (`whisper-cpp`)

Local speech-to-text (Whisper) in C++; CPU-friendly, timestamps, SRT output.

- **Reach for it when:** transcribe speech locally/offline; subtitles with timestamps
- **Interface:** cli, library
- **In → out:** .wav 16kHz, model file → transcript text, .srt subtitles
- **Install:** `build from github.com/ggml-org/whisper.cpp; download a ggml model`
- **Usage:** `./whisper-cli -m models/ggml-base.en.bin -f in.wav -osrt`
- **Constraints:** headless yes · GPU optional · network none · linux, macos, windows
  - Input must be 16 kHz WAV for the CLI; convert with ffmpeg first. Model size trades accuracy vs speed.
- **Alternatives:** faster-whisper, vosk
- **Verify:** spot-check transcript against audio at 2-3 timestamps; SRT timings monotonic
- **License:** MIT · **Docs:** https://github.com/ggml-org/whisper.cpp · checked 2026-12-16
