# Procedural 3D → 2D sprite sheet

**Intent:** a game needs 2D sprites, but the character/object is easier to
build as code. Model it in 3D, render fixed angles, pack frames into an atlas.

**Tools:** `threejs` or `blender` → `imagemagick` → `texturepacker`/`aseprite`

1. Build the model procedurally (Three.js scene, or Blender Python script).
   Keep one function per part; no downloaded meshes unless licensed for it.
2. Render each direction/frame at fixed size with transparent background.
   Three.js headless: render in a page driven by Playwright, screenshot the
   canvas per angle. Blender: `blender -b model.blend -o frames/frame_ -f 1`
   (set render engine, resolution, and film transparency in the .blend/script).
3. Trim and normalize frames so the anchor point is identical in every frame:
   `magick mogrify -trim +repage frames/*.png` — only if anchor drift is
   acceptable; otherwise skip trimming and keep full-frame sprites.
4. Pack: `TexturePacker --sheet atlas.png --data atlas.json frames/` or
   Aseprite CLI export. Keep the JSON atlas; the game reads rects from it.
5. **Verify:** frame count equals directions × animation frames; every frame
   has the same anchor (overlay first/last frame at 50% opacity); atlas PNG
   is non-empty and atlas JSON rects stay inside its dimensions
   (`magick identify atlas.png`).
