# Audio → transcript, then clip by time

**Intent:** transcribe speech locally and cut the segment that matters.

**Tools:** `whisper-cpp` or `faster-whisper` → `ffmpeg`

1. Normalize: `ffmpeg -i in.mp3 -ar 16000 -ac 1 in.wav`
2. Transcribe with timestamps (whisper.cpp `-osrt`, or faster-whisper
   segments). Pick model size by accuracy need vs. speed; do not default to
   the largest.
3. Clip: `ffmpeg -ss 00:01:10 -to 00:01:25 -i in.mp3 clip.mp3`
4. **Verify:** transcript spot-checked against audio at 2–3 timestamps;
   clip duration matches the requested range (`ffprobe`); names/numbers in
   the transcript are treated as unverified until heard.
