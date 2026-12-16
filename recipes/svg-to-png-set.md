# SVG → PNG set at exact sizes

**Intent:** app icons / favicons / store assets at several exact pixel sizes,
deterministically, no browser.

**Tools:** `resvg` (or `imagemagick` when effects are needed)

1. `resvg -w 512 icon.svg icon-512.png` — repeat per size
   (16, 32, 48, 192, 512 as needed). Height scales from the viewBox;
   pass `-h` too only when the target is not square.
2. **Verify:** `magick identify icon-*.png` shows exact dimensions for each;
   smallest size is still readable (view it, do not assume); transparency
   preserved where expected.
