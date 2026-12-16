<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Game Development

Engines, ECS, physics, pathfinding, tilemaps, sprite atlases.

**Intents:** build a game or game logic headlessly; physics / pathfinding simulation; sprite sheets and atlases; tilemaps and levels

| Tool | In → out | Interface |
|---|---|---|
| animsmith (`animsmith`) | .glb/.gltf with animation, .fbx → lint findings, HTML report | cli, library |
| Aseprite (`aseprite`) | .aseprite, frame PNGs → sprite sheet PNG, atlas JSON | cli, desktop-app |
| Avian (`avian`) | Bevy entities/components → simulated transforms | library |
| Bevy (`bevy`) | Rust code → game binary, sim traces | library |
| Box2D (`box2d`) | bodies/fixtures/joints → simulated transforms | library |
| Fyrox (`fyrox`) | Rust game code + assets → game binary | library, desktop-app |
| Godot (`godot`) | Godot project → exported game builds, headless run output | cli, desktop-app |
| LDtk (`ldtk`) | level design → level JSON, PNG renders | desktop-app |
| Matter.js (`matter-js`) | JS bodies/constraints → canvas physics sim | library, browser |
| Parry (`parry`) | shapes + poses → contacts, ray hits, distances | library |
| Phaser (`phaser`) | JS/TS game code, assets → playable web game | library, browser |
| PixiJS (`pixijs`) | JS scene/sprites → WebGL canvas | library, browser |
| Rapier (`rapier`) | scene bodies/forces → simulated transforms/events | library, browser |
| Recast & Detour (`recastnavigation`) | level geometry → navmesh, paths | library, cli |
| rerecast (`rerecast`) | level mesh → navmesh, paths | library |
| texture_packer (Rust crate) (`texture-packer-rs`) | sprite images → atlas image + rects | library |
| TexturePacker (`texturepacker`) | frame PNGs → atlas PNG, atlas JSON/XML | cli, desktop-app |
| Tiled (`tiled`) | .tmx, tilesets → map JSON/TMX, rendered map PNG | cli, desktop-app |
| Unity (`unity`) | Unity project → platform builds, test reports | cli, desktop-app |
| Unreal Engine (`unreal`) | Unreal project → packaged builds | cli, desktop-app |

### animsmith (`animsmith`)

Linter for skeletal animation clips: engine-friendliness checks for glTF/GLB and FBX animations.

- **Reach for it when:** lint animation clips before engine import; CI gate for outsourced animation assets
- **Interface:** cli, library
- **In → out:** .glb/.gltf with animation, .fbx → lint findings, HTML report
- **Install:** `cargo add animsmith-core (CLI install unverified)`
- **Usage:** `let doc = animsmith_fbx::load(path)?;`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Pre-1.0: pin versions, breaking changes between minor releases.
- **Alternatives:** gltf-transform
- **Verify:** known-good clip passes; deliberately broken clip (scale/loop) is flagged
- **License:** Check repo (not verified) · **Docs:** https://github.com/mmannerm/animsmith · checked 2026-12-16

### Aseprite (`aseprite`)

Pixel-art editor with CLI: export sprite sheets, atlas JSON, frame extraction.

- **Reach for it when:** pack pixel-art frames into a sheet; extract/convert sprite frames in a pipeline
- **Interface:** cli, desktop-app
- **In → out:** .aseprite, frame PNGs → sprite sheet PNG, atlas JSON
- **Install:** `purchase/Steam, or build from source (aseprite.org)`
- **Usage:** `aseprite -b sprite.aseprite --sheet atlas.png --data atlas.json`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - CLI batch mode is the agent path; GUI not needed. License is not open-source.
- **Alternatives:** texturepacker, imagemagick
- **Verify:** atlas JSON rects inside sheet bounds; frame count matches source
- **License:** Proprietary (source-available, EULA) · **Docs:** https://www.aseprite.org/ · checked 2026-12-16

### Avian (`avian`)

Bevy physics engine (ECS-native 2D/3D rigid bodies, XPBD). Formerly bevy_xpbd.

- **Reach for it when:** physics inside Bevy ECS
- **Interface:** library
- **In → out:** Bevy entities/components → simulated transforms
- **Install:** `cargo add avian3d (or avian2d)`
- **Usage:** `cargo add avian3d`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** rapier, bevy
- **Verify:** dropped body rests on ground in a headless Bevy test
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/avianphysics/avian · checked 2026-12-16

### Bevy (`bevy`)

Rust ECS game engine; logic testable headlessly as plain Rust systems.

- **Reach for it when:** ECS game logic in Rust; deterministic tick-based sim tests
- **Interface:** library
- **In → out:** Rust code → game binary, sim traces
- **Install:** `cargo add bevy`
- **Usage:** `cargo run --release`
- **Constraints:** headless n/a · GPU optional · network none · linux, macos, windows
- **Alternatives:** godot
- **Verify:** cargo test passes; headless app update loop runs N ticks with expected state
- **License:** MIT OR Apache-2.0 · **Docs:** https://bevy.org/ · checked 2026-12-16

### Box2D (`box2d`)

Classic 2D rigid-body physics; ports in every language.

- **Reach for it when:** 2D physics in a game; deterministic physics tests
- **Interface:** library
- **In → out:** bodies/fixtures/joints → simulated transforms
- **Install:** `apt install libbox2d-dev (or language port)`
- **Usage:** `cmake -B build && cmake --build build`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** rapier, matter-js
- **Verify:** fixed-step sim is repeatable: same inputs, same final positions
- **License:** MIT · **Docs:** https://box2d.org/ · checked 2026-12-16

### Fyrox (`fyrox`)

Rust game engine with editor: 3D/2D, physics, animation, UI.

- **Reach for it when:** full Rust game engine with editor
- **Interface:** library, desktop-app
- **In → out:** Rust game code + assets → game binary
- **Install:** `cargo add fyrox`
- **Usage:** `cargo add fyrox`
- **Constraints:** headless yes · GPU optional · network none · linux, macos, windows
- **Alternatives:** bevy, godot
- **Verify:** example scene runs; headless logic tests pass
- **License:** MIT · **Docs:** https://fyrox.rs/ · checked 2026-12-16

### Godot (`godot`)

Open-source game engine; headless export and scripted scene runs, GDScript/C#.

- **Reach for it when:** build a 2D/3D game; headless game logic tests/exports
- **Interface:** cli, desktop-app
- **In → out:** Godot project → exported game builds, headless run output
- **Install:** `download from godotengine.org`
- **Usage:** `godot --headless --export-release 'Linux' build/game.x86_64`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Export needs matching export templates installed.
- **Alternatives:** bevy, unity
- **Verify:** export artifact exists and headless run reaches main scene without errors
- **License:** MIT · **Docs:** https://godotengine.org/ · checked 2026-12-16

### LDtk (`ldtk`)

2D level editor with clean JSON output; auto-tiling rules.

- **Reach for it when:** author 2D levels with JSON output; auto-tiled levels for a custom engine
- **Interface:** desktop-app
- **In → out:** level design → level JSON, PNG renders
- **Install:** `download from ldtk.io`
- **Usage:** `open LDtk, export project JSON`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
- **Alternatives:** tiled
- **Verify:** exported JSON parses and entity/layer counts match design
- **License:** MIT · **Docs:** https://ldtk.io/ · checked 2026-12-16

### Matter.js (`matter-js`)

2D physics for the browser; quick prototypes and web games.

- **Reach for it when:** browser 2D physics quickly
- **Interface:** library, browser
- **In → out:** JS bodies/constraints → canvas physics sim
- **Install:** `npm i matter-js`
- **Usage:** `import Matter from 'matter-js'; const engine = Matter.Engine.create();`
- **Constraints:** headless yes · GPU none · network none · browser, node
- **Alternatives:** rapier, box2d
- **Verify:** bodies fall and rest on ground in a stepped test
- **License:** MIT · **Docs:** https://brm.io/matter-js/ · checked 2026-12-16

### Parry (`parry`)

Rust collision detection: shapes, ray casts, contact manifolds, distance queries (Dimforge).

- **Reach for it when:** collision/raycast queries in Rust; 2D/3D shape intersection tests
- **Interface:** library
- **In → out:** shapes + poses → contacts, ray hits, distances
- **Install:** `cargo add parry2d (or parry3d)`
- **Usage:** `cargo add parry3d`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** rapier
- **Verify:** known overlapping pair reports contact; separated pair reports distance > 0
- **License:** Apache-2.0 · **Docs:** https://parry.rs/ · checked 2026-12-16

### Phaser (`phaser`)

Browser 2D game framework: scenes, sprites, physics, input, audio.

- **Reach for it when:** 2D game in the browser fast
- **Interface:** library, browser
- **In → out:** JS/TS game code, assets → playable web game
- **Install:** `npm i phaser`
- **Usage:** `import Phaser from 'phaser'; new Phaser.Game({ type: Phaser.AUTO });`
- **Constraints:** headless yes · GPU none · network none · browser
- **Alternatives:** pixijs, godot
- **Verify:** game boots in headless browser, canvas non-blank, no console errors
- **License:** MIT · **Docs:** https://phaser.io/ · checked 2026-12-16

### PixiJS (`pixijs`)

Fast 2D WebGL renderer for browser games/apps; bring your own game logic.

- **Reach for it when:** 2D rendering/sprites in browser; interactive canvas graphics
- **Interface:** library, browser
- **In → out:** JS scene/sprites → WebGL canvas
- **Install:** `npm i pixi.js`
- **Usage:** `import { Application } from 'pixi.js';`
- **Constraints:** headless yes · GPU none · network none · browser
- **Alternatives:** phaser, threejs
- **Verify:** screenshot shows expected sprites at expected positions
- **License:** MIT · **Docs:** https://pixijs.com/ · checked 2026-12-16

### Rapier (`rapier`)

2D/3D physics engine (Rust, JS/WASM bindings); deterministic-ish simulation.

- **Reach for it when:** physics simulation in game/sim; collision and rigid bodies headlessly
- **Interface:** library, browser
- **In → out:** scene bodies/forces → simulated transforms/events
- **Install:** `cargo add rapier2d (or npm i @dimforge/rapier2d-compat)`
- **Usage:** `cargo add rapier2d`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** box2d, matter-js
- **Verify:** stepped sim: bodies settle, no NaN positions, energy sane
- **License:** Apache-2.0 · **Docs:** https://rapier.rs/ · checked 2026-12-16

### Recast & Detour (`recastnavigation`)

Industry-standard navmesh generation (Recast) + runtime pathfinding (Detour), C++.

- **Reach for it when:** navmesh generation for a game level; runtime pathfinding/crowd
- **Interface:** library, cli
- **In → out:** level geometry → navmesh, paths
- **Install:** `build from github.com/recastnavigation/recastnavigation`
- **Usage:** `cmake -B build && cmake --build build`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** rerecast
- **Verify:** path between known points; poly count sane for level size
- **License:** Zlib · **Docs:** https://github.com/recastnavigation/recastnavigation · checked 2026-12-16

### rerecast (`rerecast`)

Rust port of Recast/Detour: navmesh generation and pathfinding queries.

- **Reach for it when:** generate navmesh from level geometry; pathfinding queries in Rust
- **Interface:** library
- **In → out:** level mesh → navmesh, paths
- **Install:** `cargo add rerecast`
- **Usage:** `cargo add rerecast`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Check crate maturity/API against upstream Recast concepts before committing.
- **Alternatives:** recastnavigation
- **Verify:** path found between two known points; unreachable point returns none
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/janhohenheim/rerecast · checked 2026-12-16

### texture_packer (Rust crate) (`texture-packer-rs`)

Rust sprite/texture atlas packing library (Piston ecosystem).

- **Reach for it when:** pack textures into an atlas from Rust code
- **Interface:** library
- **In → out:** sprite images → atlas image + rects
- **Install:** `cargo add texture_packer`
- **Usage:** `cargo add texture_packer`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** texturepacker, aseprite
- **Verify:** every sprite rect inside atlas; count matches inputs
- **License:** MIT · **Docs:** https://github.com/PistonDevelopers/texture_packer · checked 2026-12-16

### TexturePacker (`texturepacker`)

Sprite sheet packer for many engines; CLI automation, trimming, polygon packing.

- **Reach for it when:** pack sprites into an atlas with metadata; trim/pack game textures in build pipeline
- **Interface:** cli, desktop-app
- **In → out:** frame PNGs → atlas PNG, atlas JSON/XML
- **Install:** `download from codeandweb.com`
- **Usage:** `TexturePacker --sheet atlas.png --data atlas.json frames/`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** aseprite, imagemagick
- **Verify:** atlas rects within sheet; every input frame present in data file
- **License:** Proprietary (free tier limits) · **Docs:** https://www.codeandweb.com/texturepacker · checked 2026-12-16

### Tiled (`tiled`)

Tile map editor; TMX/JSON maps, CLI export for pipelines.

- **Reach for it when:** author/export tilemaps; convert maps between formats in build
- **Interface:** cli, desktop-app
- **In → out:** .tmx, tilesets → map JSON/TMX, rendered map PNG
- **Install:** `apt install tiled`
- **Usage:** `tiled --export-map map.tmx map.json`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** ldtk
- **Verify:** exported map layer sizes and tile ids match source
- **License:** BSD-2-Clause (GPL parts) · **Docs:** https://www.mapeditor.org/ · checked 2026-12-16

### Unity (`unity`)

Commercial game engine; batch-mode builds and tests from CLI.

- **Reach for it when:** commercial cross-platform game; CI builds/tests of a Unity project
- **Interface:** cli, desktop-app
- **In → out:** Unity project → platform builds, test reports
- **Install:** `Unity Hub install`
- **Usage:** `Unity -batchmode -nographics -projectPath . -runTests -testPlatform EditMode`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - License/activation in CI is the usual blocker; editor install is huge.
- **Alternatives:** godot, unreal
- **Verify:** batchmode exit code 0 and test report XML shows passes
- **License:** Proprietary · **Docs:** https://unity.com/ · checked 2026-12-16

### Unreal Engine (`unreal`)

High-end 3D engine; command-line cooking/packaging and automation tests.

- **Reach for it when:** AAA-style 3D game; headless cook/package in CI
- **Interface:** cli, desktop-app
- **In → out:** Unreal project → packaged builds
- **Install:** `Epic Games Launcher install`
- **Usage:** `RunUAT BuildCookRun -project=Game.uproject -cook -stage -pak`
- **Constraints:** headless yes · GPU optional · network none · linux, macos, windows
  - Very large install; cook times dominate CI.
- **Alternatives:** unity, godot
- **Verify:** packaged build launches and automation tests pass
- **License:** Proprietary (royalty terms) · **Docs:** https://www.unrealengine.com/ · checked 2026-12-16
