<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# SVG, 2D Vector & Image

Vector generation/optimization/rasterization and raster image processing.

**Intents:** create or optimize SVG; SVG to PNG or PNG to SVG; resize/crop/convert images; icons and sprite assets

| Tool | In → out | Interface |
|---|---|---|
| cavif (`cavif`) | .png, .jpg → .avif | cli |
| FFmpeg (images) (`ffmpeg-image`) | .png, .jpg → converted raster | cli |
| GIMP (`gimp`) | raster images, .xcf → edited raster | desktop-app, cli |
| image-rs (image crate) (`image-rs`) | raster image bytes → encoded/transformed image | library |
| ImageMagick (`imagemagick`) | .png, .jpg, .webp, most raster formats → converted/edited raster, identify report | cli |
| Inkscape (`inkscape`) | .svg → .png, .pdf, edited .svg | cli, desktop-app |
| Krita (`krita`) | .kra, brush strokes → painted frames/images | desktop-app |
| libvips (`libvips`) | large raster images → processed raster | cli, library |
| Lucide (`lucide`) | icon name → SVG / framework component | library, browser |
| Lyon (`lyon`) | path commands → triangle mesh (vertices/indices) | library |
| oxipng (`oxipng`) | .png → smaller .png (same pixels) | cli, library |
| Pillow (`pillow`) | .png, .jpg, raw buffers → edited raster image | library |
| Potrace (`potrace`) | .pbm, .bmp → .svg, .eps, .pdf | cli |
| resvg (`resvg`) | .svg → .png | cli, library |
| sharp (`sharp`) | .png, .jpg, .svg, .webp → resized/converted raster | library |
| svgcleaner (`svgcleaner`) | .svg → cleaned .svg | cli |
| SVGO (`svgo`) | .svg → optimized .svg | cli, library |
| VTracer (`vtracer`) | .png, .jpg → .svg | cli, library, browser |

### cavif (`cavif`)

AVIF encoder CLI (Rust, rav1e-based): high-quality still-image AVIF.

- **Reach for it when:** encode AVIF stills; shrink web images hard
- **Interface:** cli
- **In → out:** .png, .jpg → .avif
- **Install:** `cargo install cavif`
- **Usage:** `cavif image.png -o image.avif`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - AVIF encode is slow at high quality settings; check target browser support.
- **Alternatives:** imagemagick, sharp
- **Verify:** decoded AVIF dimensions/colors match; size vs PNG/JPEG recorded
- **License:** BSD-3-Clause · **Docs:** https://github.com/kornelski/cavif-rs · checked 2026-12-16

### FFmpeg (images) (`ffmpeg-image`)

Still-image conversion/filtering when FFmpeg is already the pipeline (see also ffmpeg in video).

- **Reach for it when:** image conversion inside an FFmpeg pipeline
- **Interface:** cli
- **In → out:** .png, .jpg → converted raster
- **Install:** `apt install ffmpeg`
- **Usage:** `ffmpeg -i in.png -vf scale=512:-1 out.webp`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick
- **Verify:** ffprobe/identify output dimensions
- **License:** LGPL-2.1+ (build-dependent) · **Docs:** https://ffmpeg.org/ · checked 2026-12-16

### GIMP (`gimp`)

Raster image editor; batch mode via Script-Fu/Python for pipelines.

- **Reach for it when:** photo/image editing; batch image ops with editor-grade filters
- **Interface:** desktop-app, cli
- **In → out:** raster images, .xcf → edited raster
- **Install:** `apt install gimp`
- **Usage:** `gimp -i -b '(python-fu-console 1)' -b '(gimp-quit 0)'`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick, krita
- **Verify:** exported file dimensions/colorspace checked with identify
- **License:** GPL-3.0 · **Docs:** https://www.gimp.org/ · checked 2026-12-16

### image-rs (image crate) (`image-rs`)

Rust image library: decode/encode PNG/JPEG/WebP/GIF, basic transforms.

- **Reach for it when:** image decode/encode in Rust; thumbnails/transforms in a Rust service
- **Interface:** library
- **In → out:** raster image bytes → encoded/transformed image
- **Install:** `cargo add image`
- **Usage:** `cargo add image`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** pillow, sharp
- **Verify:** round-trip dimensions/format; pixel spot-check
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/image-rs/image · checked 2026-12-16

### ImageMagick (`imagemagick`)

Raster image Swiss-army CLI: convert, resize, crop, composite, identify, montage.

- **Reach for it when:** resize/crop/convert images in bulk; composite or montage frames; inspect image dimensions/metadata
- **Interface:** cli
- **In → out:** .png, .jpg, .webp, most raster formats → converted/edited raster, identify report
- **Install:** `apt install imagemagick`
- **Usage:** `magick in.png -resize 512x512 out.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Delegate libraries decide format support (WebP/HEIC may need extras); SVG rendering delegate is weaker than resvg. Ubuntu/Debian ship v6: commands are convert/identify, not magick (probed 2026-12-16).
- **Alternatives:** pillow, sharp, resvg
- **Verify:** magick identify output shows exact dimensions/format
- **License:** ImageMagick License (Apache-style) · **Docs:** https://imagemagick.org/ · checked 2026-12-16

### Inkscape (`inkscape`)

Vector editor with CLI: SVG editing, export to PNG/PDF, batch actions.

- **Reach for it when:** edit/create SVG artwork; batch-export SVG to PNG/PDF with full rendering
- **Interface:** cli, desktop-app
- **In → out:** .svg → .png, .pdf, edited .svg
- **Install:** `apt install inkscape`
- **Usage:** `inkscape in.svg --export-type=png --export-width=512 -o out.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Heavier than resvg but renders text/filters closer to the editor.
- **Alternatives:** resvg, svgo
- **Verify:** export dimensions exact; text not substituted/missing
- **License:** GPL-3.0 · **Docs:** https://inkscape.org/ · checked 2026-12-16

### Krita (`krita`)

Digital painting app; animation frames, batch export.

- **Reach for it when:** digital painting / 2D animation frames
- **Interface:** desktop-app
- **In → out:** .kra, brush strokes → painted frames/images
- **Install:** `apt install krita`
- **Usage:** `krita --export in.kra --export-filename out.png`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
- **Alternatives:** gimp, aseprite
- **Verify:** exported frames count/size match canvas
- **License:** GPL-3.0 · **Docs:** https://krita.org/ · checked 2026-12-16

### libvips (`libvips`)

Streaming image processing engine; huge images in low memory. CLI: vips.

- **Reach for it when:** process very large images in low memory; batch image conversion fast
- **Interface:** cli, library
- **In → out:** large raster images → processed raster
- **Install:** `apt install libvips-tools`
- **Usage:** `vips thumbnail in.jpg out.jpg 512`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick, sharp
- **Verify:** output dimensions exact; memory stayed bounded on the big input
- **License:** LGPL-2.1 · **Docs:** https://www.libvips.org/ · checked 2026-12-16

### Lucide (`lucide`)

Open icon library (Feather fork): 1500+ clean SVG icons, packages for every framework. (Nearest famous match for the unverified name 'icon-toolkit'.)

- **Reach for it when:** icons for an app/site UI; SVG icon set with framework components
- **Interface:** library, browser
- **In → out:** icon name → SVG / framework component
- **Install:** `npm i lucide (or lucide-react etc.)`
- **Usage:** `import { Camera } from 'lucide-react';`
- **Constraints:** headless yes · GPU none · network none · browser, node
- **Alternatives:** font-awesome
- **Verify:** icon renders at intended size/stroke in a screenshot
- **License:** ISC · **Docs:** https://github.com/lucide-icons/lucide · checked 2026-12-16

### Lyon (`lyon`)

Rust path tessellation: turn SVG-style paths into GPU triangles.

- **Reach for it when:** tessellate vector paths for GPU rendering; SVG path to triangles in Rust
- **Interface:** library
- **In → out:** path commands → triangle mesh (vertices/indices)
- **Install:** `cargo add lyon`
- **Usage:** `cargo add lyon`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** resvg
- **Verify:** tessellated area approximates path area; indices in range
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/nical/lyon · checked 2026-12-16

### oxipng (`oxipng`)

Lossless PNG optimizer in Rust; strips/recompresses without pixel changes.

- **Reach for it when:** shrink PNGs losslessly; CI asset-size gate
- **Interface:** cli, library
- **In → out:** .png → smaller .png (same pixels)
- **Install:** `cargo install oxipng (or brew install oxipng)`
- **Usage:** `oxipng -o 4 image.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick
- **Verify:** pixels identical (compare hash of decoded data); size went down
- **License:** MIT · **Docs:** https://github.com/oxipng/oxipng · checked 2026-12-16

### Pillow (`pillow`)

Python imaging library: open, transform, draw, and save raster images.

- **Reach for it when:** process images in Python; draw text/shapes onto images; generate placeholder/test images
- **Interface:** library
- **In → out:** .png, .jpg, raw buffers → edited raster image
- **Install:** `pip install pillow`
- **Usage:** `from PIL import Image; Image.open('in.png').resize((512,512)).save('out.png')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick, sharp
- **Verify:** saved image size/mode match intent; reopen and check
- **License:** MIT-CMU (HPND) · **Docs:** https://pillow.readthedocs.io/ · checked 2026-12-16

### Potrace (`potrace`)

Bitmap tracing to smooth vector outlines; classic for monochrome logos/line art.

- **Reach for it when:** trace monochrome bitmap to vector; clean line-art vectorization
- **Interface:** cli
- **In → out:** .pbm, .bmp → .svg, .eps, .pdf
- **Install:** `apt install potrace`
- **Usage:** `potrace logo.pbm -s -o logo.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** vtracer
- **Verify:** rendered SVG matches source silhouette
- **License:** GPL-2.0 · **Docs:** https://potrace.sourceforge.net/ · checked 2026-12-16

### resvg (`resvg`)

Fast deterministic SVG renderer to PNG; no browser needed.

- **Reach for it when:** convert SVG to PNG deterministically; render icons at exact sizes
- **Interface:** cli, library
- **In → out:** .svg → .png
- **Install:** `cargo install resvg (or release binary)`
- **Usage:** `resvg -w 512 icon.svg icon-512.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Fonts must be available to it; text renders with system/loaded fonts, not browser layout.
- **Alternatives:** imagemagick, playwright
- **Verify:** PNG dimensions exact and non-blank (identify / pixel check)
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/linebender/resvg · checked 2026-12-16

### sharp (`sharp`)

Fast Node image processing (libvips): resize, convert, composite, SVG input.

- **Reach for it when:** image pipeline in Node; fast thumbnail/format conversion service
- **Interface:** library
- **In → out:** .png, .jpg, .svg, .webp → resized/converted raster
- **Install:** `npm i sharp`
- **Usage:** `import sharp from 'sharp'; await sharp('in.png').resize(512).toFile('out.webp')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** imagemagick, pillow
- **Verify:** output metadata (sharp().metadata()) matches size/format
- **License:** Apache-2.0 · **Docs:** https://sharp.pixelplumbing.com/ · checked 2026-12-16

### svgcleaner (`svgcleaner`)

SVG cleaner/optimizer (RazrFalcon); predecessor ideas folded into resvg/usvg. Archived upstream.

- **Reach for it when:** clean editor-exported SVG (legacy pipelines)
- **Interface:** cli
- **In → out:** .svg → cleaned .svg
- **Install:** `cargo install svgcleaner`
- **Usage:** `svgcleaner in.svg out.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Development slowed/less active — prefer SVGO/usvg for new pipelines.
- **Alternatives:** svgo, resvg
- **Verify:** render before/after and pixel-compare
- **License:** GPL-2.0 · **Docs:** https://github.com/RazrFalcon/svgcleaner · checked 2026-12-16

### SVGO (`svgo`)

SVG optimizer: removes editor cruft, minifies paths, keeps rendering identical.

- **Reach for it when:** shrink/clean an SVG; strip editor metadata from exported SVG
- **Interface:** cli, library
- **In → out:** .svg → optimized .svg
- **Install:** `npm i -g svgo`
- **Usage:** `svgo in.svg -o out.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** resvg
- **Verify:** render before/after with resvg and compare pixels; size went down
- **License:** MIT · **Docs:** https://svgo.dev/ · checked 2026-12-16

### VTracer (`vtracer`)

Raster-to-vector tracing: PNG/JPG logos and sprites to layered SVG.

- **Reach for it when:** turn a PNG logo into SVG; vectorize flat-color artwork
- **Interface:** cli, library, browser
- **In → out:** .png, .jpg → .svg
- **Install:** `cargo install vtracer-cli (or pip install vtracer)`
- **Usage:** `vtracer logo.png logo.svg`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Flat-color art traces well; photos produce huge path counts — wrong tool there.
- **Alternatives:** potrace
- **Verify:** render SVG back to PNG and compare silhouette/colors at ship size
- **License:** MIT · **Docs:** https://github.com/visioncortex/vtracer · checked 2026-12-16
