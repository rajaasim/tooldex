<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# 3D & Spatial

Procedural meshes, CAD, glTF, rigging, headless 3D rendering.

**Intents:** build or edit a 3D model in code; render 3D frames/sprites headlessly; convert mesh formats; CAD / parametric parts

| Tool | In → out | Interface |
|---|---|---|
| Assimp (`assimp`) | .obj, .fbx, .dae, .stl → .glb, .obj, model info text | cli, library |
| Babylon.js (`babylonjs`) | JS/TS scene code, glTF/GLB → WebGL/WebGPU canvas | library, browser |
| Blender (`blender`) | .blend, .obj, .glb, Python script → .glb, .png frames, .blend | cli, desktop-app, library |
| CadQuery (`cadquery`) | Python script → .step, .stl, .svg projection | library |
| COLMAP (`colmap`) | image folder → sparse model, dense point cloud/mesh | cli, desktop-app, library |
| Dust3D (`dust3d`) | node skeleton design → .glb, .fbx, watertight mesh | desktop-app |
| glTF Transform (`gltf-transform`) | .glb, .gltf → optimized .glb, inspection report | cli, library |
| gltf-viewer (bwasty) (`gltf-viewer-bwasty`) | .gltf, .glb → rendered view, screenshot (headless only on macOS) | cli, desktop-app |
| Manifold (`manifold`) | mesh buffers → boolean-result mesh | library |
| NAT3D (nat3d-* crates) (`nat3d`) | scene/geometry data → native .nat, format exports (partially verified) | library |
| OpenSCAD (`openscad`) | .scad script → .stl, .3mf, .png preview | cli, desktop-app |
| Sculta (`sculta`) | Sculta-Pipe text recipe → .glb, .obj, .stl, .3mf, .step, preview PNG, SVG drawing | cli, mcp, library, browser |
| Three.js (`threejs`) | JS scene code, glTF/GLB → WebGL canvas, PNG frames (via screenshot) | library, browser |
| trimesh (`trimesh`) | .stl, .obj, .glb → mesh stats, repaired mesh, point cloud | library |
| truck (`truck`) | Rust geometry code → B-rep solids, meshes | library |

### Assimp (`assimp`)

Imports/exports 40+ 3D model formats; CLI for conversion and inspection.

- **Reach for it when:** convert mesh formats without Blender; inspect a model file's meshes/materials
- **Interface:** cli, library
- **In → out:** .obj, .fbx, .dae, .stl → .glb, .obj, model info text
- **Install:** `apt install assimp-utils`
- **Usage:** `assimp export model.fbx model.glb`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** blender, gltf-transform
- **Verify:** output file loads (re-import or info command) and mesh count matches source
- **License:** BSD-3-Clause · **Docs:** https://github.com/assimp/assimp · checked 2026-12-16

### Babylon.js (`babylonjs`)

Browser 3D engine with physics, GUI, and asset pipeline built in.

- **Reach for it when:** full 3D game/app in browser; 3D scene with physics and UI built in
- **Interface:** library, browser
- **In → out:** JS/TS scene code, glTF/GLB → WebGL/WebGPU canvas
- **Install:** `npm i @babylonjs/core`
- **Usage:** `import { Engine, Scene } from '@babylonjs/core';`
- **Constraints:** headless yes · GPU none · network none · browser
- **Alternatives:** threejs
- **Verify:** canvas renders non-blank frame in headless browser screenshot
- **License:** Apache-2.0 · **Docs:** https://www.babylonjs.com/ · checked 2026-12-16

### Blender (`blender`)

Full 3D suite usable headlessly: modeling, UV, baking, rigging, rendering, format conversion via Python.

- **Reach for it when:** automate mesh cleanup/UV/baking; convert .blend/.obj/.glb formats; render frames without a GUI
- **Interface:** cli, desktop-app, library
- **In → out:** .blend, .obj, .glb, Python script → .glb, .png frames, .blend
- **Install:** `apt install blender (or blender.org download)`
- **Usage:** `blender -b model.blend --python script.py -o frames/frame_ -f 1`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Large install; startup cost per invocation — batch work into one script run.
- **Alternatives:** threejs, assimp
- **Verify:** exit code 0 and output files exist with expected frame count/size
- **License:** GPL-3.0 · **Docs:** https://www.blender.org/ · checked 2026-12-16

### CadQuery (`cadquery`)

Python parametric CAD on OpenCascade; STEP/STL export, real B-rep geometry.

- **Reach for it when:** CAD parts in Python with STEP export; precise parametric geometry
- **Interface:** library
- **In → out:** Python script → .step, .stl, .svg projection
- **Install:** `pip install cadquery`
- **Usage:** `import cadquery as cq; cq.Workplane('XY').box(10,10,10).exportStl('box.stl')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Heavy native dependency (OCP/OpenCascade); conda/pip wheels are large.
- **Alternatives:** openscad
- **Verify:** exported solid volume/bounding box matches design intent
- **License:** Apache-2.0 · **Docs:** https://cadquery.readthedocs.io/ · checked 2026-12-16

### COLMAP (`colmap`)

Photogrammetry: camera poses and sparse/dense 3D reconstruction from photo sets.

- **Reach for it when:** 3D reconstruction from photos; camera pose estimation
- **Interface:** cli, desktop-app, library
- **In → out:** image folder → sparse model, dense point cloud/mesh
- **Install:** `conda install colmap (or docker run colmap/colmap)`
- **Usage:** `colmap automatic_reconstructor --workspace_path project --image_path project/images`
- **Constraints:** headless yes · GPU optional · network none · linux, macos, windows
  - Dense MVS effectively wants CUDA GPU; CPU is slow.
- **Alternatives:** meshroom
- **Verify:** registered-image count sane; sparse model files exist and view correctly
- **License:** BSD-3-Clause · **Docs:** https://github.com/colmap/colmap · checked 2026-12-16

### Dust3D (`dust3d`)

Node-based low-poly 3D modeler: auto UV, auto-rigging, procedural animation, GLB/FBX export.

- **Reach for it when:** quick low-poly character/prop blockout; auto-rigged game asset fast
- **Interface:** desktop-app
- **In → out:** node skeleton design → .glb, .fbx, watertight mesh
- **Install:** `download from dust3d.org (Flathub on Linux)`
- **Usage:** `open Dust3D, model with nodes, export GLB`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
- **Alternatives:** blender, sculta
- **Verify:** exported GLB loads in engine/viewer; rig bones present if rigged
- **License:** MIT · **Docs:** https://github.com/huxingyi/dust3d · checked 2026-12-16

### glTF Transform (`gltf-transform`)

Inspect, optimize, and transform glTF/GLB: prune, dedupe, compress textures, resize.

- **Reach for it when:** shrink/optimize a GLB for web or game; inspect glTF contents
- **Interface:** cli, library
- **In → out:** .glb, .gltf → optimized .glb, inspection report
- **Install:** `npm i -g @gltf-transform/cli`
- **Usage:** `gltf-transform optimize in.glb out.glb`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** assimp, blender
- **Verify:** output GLB smaller or equal and still loads in a viewer/three.js
- **License:** MIT · **Docs:** https://gltf-transform.dev/ · checked 2026-12-16

### gltf-viewer (bwasty) (`gltf-viewer-bwasty`)

Rust glTF 2.0 viewer (plain OpenGL, reference PBR). Name is generic — this is bwasty's, not Khronos Sample Viewer or three-gltf-viewer.

- **Reach for it when:** inspect/preview a glTF/GLB model locally
- **Interface:** cli, desktop-app
- **In → out:** .gltf, .glb → rendered view, screenshot (headless only on macOS)
- **Install:** `cargo install gltf-viewer`
- **Usage:** `gltf-viewer model.glb`
- **Constraints:** headless no · GPU optional · network none · linux, macos, windows
  - Animations not implemented. Bare name 'gltf-viewer' is ambiguous across several tools.
- **Alternatives:** threejs, gltf-transform
- **Verify:** model renders with expected materials/scale; screenshot viewed
- **License:** Unlicense · **Docs:** https://github.com/bwasty/gltf-viewer · checked 2026-12-16

### Manifold (`manifold`)

Guaranteed-manifold mesh booleans (union/difference/intersection) as a library.

- **Reach for it when:** reliable mesh boolean operations; CSG on triangle meshes
- **Interface:** library
- **In → out:** mesh buffers → boolean-result mesh
- **Install:** `pip install manifold3d`
- **Usage:** `from manifold3d import Manifold; Manifold.cube([10,10,10])`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** trimesh, blender
- **Verify:** result is manifold and volume matches analytic expectation
- **License:** Apache-2.0 · **Docs:** https://github.com/elalish/manifold · checked 2026-12-16

### NAT3D (nat3d-* crates) (`nat3d`)

Obscure Rust crate suite claiming 3D modeling/CAD/physics/rendering (nat3d-core, -modeling, -io, -sync). No verified canonical app/CLI product found.

- **Reach for it when:** evaluate an obscure Rust CAD suite (verify first)
- **Interface:** library
- **In → out:** scene/geometry data → native .nat, format exports (partially verified)
- **Install:** `cargo add nat3d-core (sub-crates individually)`
- **Usage:** `cargo add nat3d-core`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Obscure; DOI pending in headers; full format list and product status unverified. Distinct from R package 'nat'.
- **Alternatives:** truck, cadquery, sculta
- **Verify:** build a trivial scene and round-trip its native format before trusting it
- **License:** AGPL-3.0-or-later (dual-licensed, second license unverified) · **Docs:** https://docs.rs/nat3d-modeling/latest/nat3d_modeling/ · checked 2026-12-16

### OpenSCAD (`openscad`)

Parametric CAD from code; scripted parts exported to STL/3MF for printing.

- **Reach for it when:** parametric part / enclosure from code; generate STL for 3D printing
- **Interface:** cli, desktop-app
- **In → out:** .scad script → .stl, .3mf, .png preview
- **Install:** `apt install openscad`
- **Usage:** `openscad -o part.stl part.scad`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** cadquery, blender
- **Verify:** STL is manifold/watertight and bounding box matches intended dimensions
- **License:** GPL-2.0 · **Docs:** https://openscad.org/ · checked 2026-12-16

### Sculta (`sculta`)

Tiny pure-Rust headless 3D modeling engine for agents: declarative pipe language, manifold CSG booleans, zero-GPU preview renders, CLI/WASM/MCP.

- **Reach for it when:** headless 3D modeling from a text recipe; watertight mesh booleans without Blender; agent-driven CAD-ish parts via MCP
- **Interface:** cli, mcp, library, browser
- **In → out:** Sculta-Pipe text recipe → .glb, .obj, .stl, .3mf, .step, preview PNG, SVG drawing
- **Install:** `npm i sculta-3d (or npx -y sculta-3d)`
- **Usage:** `npx -y sculta-3d eval --strict --out part.glb --render part.png`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - New and fast-moving (Dec 2026); pin version. Cannot open .blend; sculpting/rigging/final render hand off to Blender.
- **Alternatives:** blender, openscad, cadquery
- **Verify:** strict eval passes manifold check; preview PNG viewed; exported GLB loads in three.js/gltf-transform
- **License:** GPL-3.0-or-later · **Docs:** https://github.com/wrong-nebula/sculta · checked 2026-12-16

### Three.js (`threejs`)

Browser 3D library: procedural meshes, materials, skeletal animation, WebGL rendering.

- **Reach for it when:** procedural 3D model in code; render multi-angle sprites from a 3D scene; interactive 3D in a web page
- **Interface:** library, browser
- **In → out:** JS scene code, glTF/GLB → WebGL canvas, PNG frames (via screenshot)
- **Install:** `npm i three`
- **Usage:** `import * as THREE from 'three'; const scene = new THREE.Scene();`
- **Constraints:** headless yes · GPU none · network none · browser
  - Headless rendering needs a browser driver such as Playwright; preserveDrawingBuffer or screenshot timing matters for canvas capture.
- **Alternatives:** babylonjs, blender
- **Verify:** screenshot frames are non-blank and the model fills the expected bounding box
- **License:** MIT · **Docs:** https://threejs.org/ · checked 2026-12-16

### trimesh (`trimesh`)

Python mesh loading, repair, voxelization, boolean-ish ops, scene graphs.

- **Reach for it when:** load/repair/measure meshes in Python; voxelize or sample points on a mesh
- **Interface:** library
- **In → out:** .stl, .obj, .glb → mesh stats, repaired mesh, point cloud
- **Install:** `pip install trimesh`
- **Usage:** `import trimesh; m = trimesh.load('model.stl'); print(m.volume)`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** assimp
- **Verify:** mesh.is_watertight and volume/area in expected range
- **License:** MIT · **Docs:** https://trimesh.org/ · checked 2026-12-16

### truck (`truck`)

Rust B-rep CAD kernel: NURBS surfaces, solid modeling, STEP-oriented geometry.

- **Reach for it when:** CAD kernel in Rust; NURBS/B-rep geometry in code
- **Interface:** library
- **In → out:** Rust geometry code → B-rep solids, meshes
- **Install:** `cargo add truck-modeling (workspace crates)`
- **Usage:** `cargo add truck-modeling`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** cadquery, openscad
- **Verify:** solid volume/closed-shell check on built shape
- **License:** Apache-2.0 · **Docs:** https://github.com/ricosjp/truck · checked 2026-12-16
