# PNG logo → clean SVG

**Intent:** a raster logo/icon must become a scalable vector, small and clean.

**Tools:** `vtracer` → `svgo` → `resvg`

1. Start from the largest, cleanest PNG available; flat colors trace best.
2. Trace: `vtracer logo.png logo.svg`
   Tune color precision / speckle filtering if edges look noisy.
3. Optimize: `svgo logo.svg -o logo.min.svg`
4. Render back and compare against the original:
   `resvg logo.min.svg check.png` then view `check.png` next to `logo.png`
   at the sizes it will actually ship.
5. **Verify:** rendered check matches silhouette and colors at small size;
   SVG opens with no external references; file size is sane for its detail.
   If tracing produces hundreds of paths, the source is a photo, not a logo —
   stop and redraw or keep raster.
