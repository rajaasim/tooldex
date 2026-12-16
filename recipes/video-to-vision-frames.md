# Video → frames for vision inspection

**Intent:** an agent cannot watch video; extract frames it can look at.

**Tools:** `ffprobe`/`ffmpeg`

1. Probe first: `ffprobe -v error -show_entries format=duration -of csv=p=0 in.mp4`
2. Extract at a rate matched to length (1 fps short clips, less for long):
   `ffmpeg -i in.mp4 -vf fps=1 frames/%04d.png`
   For scene changes instead: `-vf "select='gt(scene,0.4)'" -vsync vfr`.
3. **Verify:** frame count ≈ duration × fps; first and last frames are not
   black/frozen duplicates; timestamps map back to frame number ÷ fps.
