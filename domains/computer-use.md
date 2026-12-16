<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Computer Use, Desktop & Phone Control

Agents and libraries that see and operate a real desktop, browser, screen, keyboard, mouse, voice interface, or Android phone.

**Intents:** let an agent operate a desktop or native app; control a browser with an AI agent (not just selectors); screenshot/inspect the screen for an agent; automate keyboard/mouse/window actions; voice-control a computer; let an agent operate an Android phone or its apps

| Tool | In → out | Interface |
|---|---|---|
| Agent S (`agent-s`) | task text, screenshot → mouse/keyboard actions | library |
| agent-browser (`agent-browser`) | shell commands, element refs like @e1 → accessibility snapshot text, screenshot, page state | cli, mcp |
| agent-desktop (`agent-desktop`) | app name, element refs → JSON accessibility snapshot, click/type actions, screenshot on request | cli, mcp, library |
| Agent-VScreen (`agent-vscreen`) | agent task/steps, app name or package → background app actions, accessibility + OCR screen perception, screenshots/frames, task timeline | cli, mcp, api |
| AndroidCtl (`androidctl`) | paired Android phone (Shizuku running), element refs from snapshot → compact screen snapshot, click/type/scroll actions, screenshots, files to/from phone | cli |
| Appium (`appium`) | capabilities, locators/actions → app actions, screenshots, element state | service, cli |
| AutoHotkey (`autohotkey`) | .ahk script → hotkey actions, window/mouse/keyboard events | cli, desktop-app |
| Browser Use (`browser-use`) | task text, model API key → completed web task, extracted data, action history | library, cli |
| Chrome DevTools MCP (`chrome-devtools-mcp`) | MCP tool calls, URL → console/network traces, performance data, screenshots | mcp |
| Cua (`cua`) | task, sandbox desktop → agent actions in VM, benchmark results | library, cli, service |
| FlaUI (`flaui`) | window/control selectors → control actions, control properties | library |
| Freefall (`freefall`) | spoken or typed task, screen stream → mouse/keyboard actions, spoken or written replies, replayable action log | desktop-app, cli, mcp |
| Hammerspoon (`hammerspoon`) | Lua config (~/.hammerspoon/init.lua) → window moves, hotkey actions, alerts | desktop-app, library |
| Microsoft UFO (UFO2/UFO3) (`ufo`) | task name/text, model API key → Windows app actions, task logs | cli, library |
| nerd-dictation (`nerd-dictation`) | microphone speech → typed text | cli |
| OmniParser (`omniparser`) | screenshot PNG → JSON elements: bbox + caption + id | library, service |
| OpenAdapt (`openadapt`) | recorded workflow, screenshots → compiled automation, verification receipts | library, cli |
| Peekaboo (`peekaboo`) | app/window target → screenshot, accessibility tree, UI actions | cli, mcp |
| Playwright MCP (`playwright-mcp`) | MCP tool calls, URL → accessibility snapshot, click/type actions, screenshot | mcp |
| PyAutoGUI (`pyautogui`) | coordinates, image file, key names → mouse/keyboard events, screenshot PNG | library |
| pywinauto (`pywinauto`) | window/control selectors → control actions, control text/state | library |
| Serenade (`serenade`) | voice commands → editor actions, dictated code | desktop-app |
| Shizuku (`shizuku`) | ADB/wireless-debugging or root start, per-app authorization → system API access for authorized apps, rish shell in terminal apps | service, library |
| SikuliX (`sikulix`) | target image PNG, script → click/type actions, match score | cli, library, desktop-app |
| Skyvern (`skyvern`) | workflow definition, starting URL → completed workflow, run recording/logs | service, library, cli |
| Stagehand (`stagehand`) | URL + code + natural-language step → page actions, structured extracted data | library, cli |
| Talon Voice (`talon-voice`) | voice commands, eye tracking, mouth noises → mouse/keyboard actions, dictated text | desktop-app |
| UI-TARS Desktop (`ui-tars-desktop`) | task text, model endpoint → desktop/browser actions | desktop-app |
| Windows-MCP (`windows-mcp`) | MCP tool calls → UI snapshot, click/type/app actions | mcp, cli |
| xdotool (`xdotool`) | window query, key/text → X11 input events, window ids | cli |
| ydotool (`ydotool`) | key codes, text → uinput keyboard/mouse events | cli |

### Agent S (`agent-s`)

Research-grade open-source desktop agent framework (Simular) with experience memory across runs.

- **Reach for it when:** build/research a desktop GUI agent; computer-use agent that improves from past runs
- **Interface:** library
- **In → out:** task text, screenshot → mouse/keyboard actions
- **Install:** `pip install gui-agents`
- **Usage:** `See repo README for Agent S3 setup with your model endpoint`
- **Constraints:** headless no · GPU none · network optional · linux, macos, windows
  - Needs a vision model endpoint; research framework, expect setup work.
- **Gotchas:** Benchmark success is far from 100%; supervise destructive actions.
- **Alternatives:** cua, ufo, ui-tars-desktop
- **Verify:** run on a VM/snapshot first; assert final app state
- **License:** Apache-2.0 · **Docs:** https://github.com/simular-ai/Agent-S · checked 2026-12-17

### agent-browser (`agent-browser`)

Vercel Labs browser CLI for agents: compact accessibility snapshot with element refs, click/fill by ref, snapshot again.

- **Reach for it when:** drive a browser from shell commands, token-cheap; agent browser control without screenshots
- **Interface:** cli, mcp
- **In → out:** shell commands, element refs like @e1 → accessibility snapshot text, screenshot, page state
- **Install:** `npm install -g agent-browser && agent-browser install`
- **Usage:** `agent-browser open https://example.com && agent-browser snapshot`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Native Rust CLI; Chrome for Testing by default, can attach to running Chrome. agent-browser mcp serves MCP over stdio.
- **Gotchas:** Refs are per-snapshot; re-snapshot before acting after page changes.
- **Alternatives:** playwright, browser-use, agent-desktop
- **Verify:** snapshot after each action and confirm the ref/state changed as expected
- **License:** Apache-2.0 · **Docs:** https://github.com/vercel-labs/agent-browser · checked 2026-12-17

### agent-desktop (`agent-desktop`)

Vercel Labs computer-use CLI: operate desktop apps through the OS accessibility tree, JSON snapshot with element refs, no screenshots needed.

- **Reach for it when:** let an agent operate native desktop apps; background desktop automation without moving the pointer
- **Interface:** cli, mcp, library
- **In → out:** app name, element refs → JSON accessibility snapshot, click/type actions, screenshot on request
- **Install:** `npm install -g agent-desktop`
- **Usage:** `agent-desktop snapshot --app Finder -i`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - No model inside; your agent runs the loop. agent-desktop mcp serves MCP over stdio.
  - macOS 13+, Windows 10 1809+, Ubuntu 24.04+. Accessibility permission required.
- **Gotchas:** Snapshots/clipboard can contain private desktop content; keep out of public logs.; Canvas/custom-drawn UI may expose nothing to the accessibility tree.
- **Alternatives:** freefall, peekaboo, windows-mcp, pywinauto
- **Verify:** snapshot again after acting and confirm element state; screenshot when layout/visual state matters, tree cannot see it
- **License:** Apache-2.0 · **Docs:** https://github.com/vercel-labs/agent-desktop · checked 2026-12-17

### Agent-VScreen (`agent-vscreen`)

Background virtual second screen on an Android phone for AI agents: apps open and are driven on an invisible display while the user keeps using the main screen, with a floating window to watch, take over, or stop. Model-agnostic; agents connect over vscreen CLI, MCP, or HTTP, locally or privately via Tailscale.

- **Reach for it when:** let an agent use phone apps without taking over the user's screen; drive Android apps in the background from phone, computer, or cloud agent; phone automation with human takeover and per-agent permissions
- **Interface:** cli, mcp, api
- **In → out:** agent task/steps, app name or package → background app actions, accessibility + OCR screen perception, screenshots/frames, task timeline
- **Install:** `Install the APK from kilolonion/agent-vscreen GitHub releases, open it, grant Shizuku (or root), tap Turn it on, then Connect > Connect a new agent and copy the message for your agent`
- **Usage:** `vscreen launch <app name|package>  # then vscreen act "step; step" and vscreen look to verify`
- **Constraints:** headless yes · GPU none · network optional · android
  - Android 11+ arm64 (Android 14+ recommended); privileges via Shizuku/compatible fork or root; also needs overlay, notifications, read-only accessibility and battery exemption.
  - Local mode listens on 127.0.0.1:18765 only; remote use goes through built-in Tailscale/Headscale, SSH, or experimental public MCP (off by default, OAuth, auto-closes).
  - No model runs on the phone; the connected agent supplies the intelligence. Per-agent tokens and permission levels; payments/high-risk actions need biometric/PIN confirmation.
- **Gotchas:** Restart Shizuku/provider after each reboot; OEM ROMs (Xiaomi/Honor/OPPO/vivo) also need auto-start and background-activity allowances or the service gets killed.; Agent tokens grant phone control: keep them private, prefer expiring tokens or the 10-minute onboarding code, never expose the local port publicly.; Young, fast-moving project (2.x beta line on main); verify the APK signing certificate against the digest in the README before installing.
- **Alternatives:** androidctl, appium, shizuku
- **Verify:** vscreen look/frames after acting and confirm the background screen state; check task recap/timeline and the floating window; user can long-press it to take over
- **License:** MIT (bundled PaddleOCR models Apache-2.0; optional icon-detector model AGPL-3.0, consent-gated) · **Docs:** https://github.com/kilolonion/agent-vscreen · checked 2026-12-17

### AndroidCtl (`androidctl`)

Playwright-like CLI for AI agents to operate apps on a real Android phone or emulator through Shizuku: compact screen snapshots with element refs, click/fill/check/scroll, screenshots, notifications, clipboard, shell scripts and file transfer. No root and no ADB for daily use after one-time pairing.

- **Reach for it when:** let an agent operate apps on the user's Android phone; read a phone screen as compact lines and act on elements; automate phone tasks from a computer agent over the network
- **Interface:** cli
- **In → out:** paired Android phone (Shizuku running), element refs from snapshot → compact screen snapshot, click/type/scroll actions, screenshots, files to/from phone
- **Install:** `pip install androidctl && androidctl apk --out androidctl.apk  # install the APK on the phone, keep CLI and app versions matched`
- **Usage:** `androidctl session open && androidctl snapshot  # then: androidctl click REF; androidctl wait --role text --name "Expected heading"`
- **Constraints:** headless no · GPU none · network required · android, linux, macos, windows
  - Phone: Android 14+ on arm64-v8a or x86_64, main user; Shizuku started via ADB or wireless debugging, root mode not supported.
  - Computer: Python 3.12+; needs a network route to the phone (LAN/Tailscale) or the ADB route; pair once with the code shown in the app, on a trusted network.
  - One session per device at a time; optional Chromium page access needs its accessibility service enabled.
- **Gotchas:** After phone reboot, restart Shizuku and turn Gateway on again before pairing/session works.; First pairing trusts the certificate the phone presents; pair on a network you trust and keep the gateway off public networks.; Stop the daemon (androidctl daemon stop) before upgrading the pip package; CLI/app version mismatch breaks sessions.
- **Alternatives:** agent-vscreen, appium, shizuku
- **Verify:** snapshot again after acting and confirm the expected element/heading (wait --role text), not just a done status; screenshot when visual layout matters; uncertain actions report UNKNOWN and are never resent automatically
- **License:** GPL-3.0-or-later · **Docs:** https://github.com/Azure99/androidctl · checked 2026-12-17

### Appium (`appium`)

Cross-platform app automation over W3C WebDriver: Android, iOS, Windows and macOS apps.

- **Reach for it when:** automate mobile/desktop apps with WebDriver; one test API across Android/iOS/desktop
- **Interface:** service, cli
- **In → out:** capabilities, locators/actions → app actions, screenshots, element state
- **Install:** `npm install -g appium && appium driver install uiautomator2`
- **Usage:** `appium  # then connect a WebDriver client to http://127.0.0.1:4723`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Each platform needs its driver + SDK/emulator setup.
- **Gotchas:** Driver/SDK version mismatch is the common failure; pin versions.
- **Alternatives:** flaui, pywinauto, playwright, androidctl, agent-vscreen
- **Verify:** assert element text/state after action; capture screenshot on failure
- **License:** Apache-2.0 · **Docs:** https://github.com/appium/appium · checked 2026-12-17

### AutoHotkey (`autohotkey`)

Windows macro/automation scripting language: hotkeys, window control, mouse/keyboard, GUI automation.

- **Reach for it when:** Windows hotkeys and macros; script window/mouse/keyboard automation on Windows
- **Interface:** cli, desktop-app
- **In → out:** .ahk script → hotkey actions, window/mouse/keyboard events
- **Install:** `Download installer from autohotkey.com (winget install AutoHotkey.AutoHotkey)`
- **Usage:** `AutoHotkey.exe script.ahk`
- **Constraints:** headless no · GPU none · network optional · windows
  - v2 syntax differs from v1; check which your script targets.
- **Gotchas:** Some games/anti-cheat and corporate policies block AHK.
- **Alternatives:** pyautogui, pywinauto, hammerspoon
- **Verify:** run script and confirm window/text state; add MsgBox/log checkpoints
- **License:** GPL-2.0 · **Docs:** https://github.com/AutoHotkey/AutoHotkey · checked 2026-12-17

### Browser Use (`browser-use`)

Python browser agent: an LLM navigates sites, clicks, types and fills forms to complete a task.

- **Reach for it when:** give a model a browser task in plain language; multi-step web workflows without writing selectors
- **Interface:** library, cli
- **In → out:** task text, model API key → completed web task, extracted data, action history
- **Install:** `pip install 'browser-use==1.0.12'`
- **Usage:** `uv add browser-use  # then Agent(task="...", llm=...) in Python`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Python 3.11+. Local browser or Browser Use Cloud; model calls cost per step.
- **Gotchas:** Bot walls/CAPTCHAs still stop it; cloud stealth is a paid add-on.
- **Alternatives:** stagehand, skyvern, agent-browser
- **Verify:** assert the final page state/data the task asked for; check action history for steps that silently failed
- **License:** MIT · **Docs:** https://github.com/browser-use/browser-use · checked 2026-12-17

### Chrome DevTools MCP (`chrome-devtools-mcp`)

Official MCP server letting coding agents control and inspect live Chrome via DevTools: debugging, performance, network.

- **Reach for it when:** agent-debug a web page in real Chrome; performance/network inspection from an agent
- **Interface:** mcp
- **In → out:** MCP tool calls, URL → console/network traces, performance data, screenshots
- **Install:** `npx chrome-devtools-mcp@latest`
- **Usage:** `Add as MCP server command: npx chrome-devtools-mcp@latest`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Needs Chrome installed. Can attach to a running Chrome instance.
- **Gotchas:** Attaching to your real Chrome exposes that profile session to the agent.
- **Alternatives:** playwright-mcp, agent-browser
- **Verify:** read console/network after navigation; confirm no errors
- **License:** BSD-3-Clause · **Docs:** https://github.com/ChromeDevTools/chrome-devtools-mcp · checked 2026-12-17

### Cua (`cua`)

Sandboxed desktops/VMs, drivers and benchmarks for computer-use agents across operating systems.

- **Reach for it when:** run a computer-use agent in an isolated desktop sandbox; evaluate/train computer-use agents
- **Interface:** library, cli, service
- **In → out:** task, sandbox desktop → agent actions in VM, benchmark results
- **Install:** `pip install cua`
- **Usage:** `See cua.ai docs quickstart for Spaces/Driver/Lume setup`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Check per-component license before shipping; root is MIT, Spaces etc. differ.
- **Gotchas:** Component licenses differ; do not assume whole repo is MIT.
- **Alternatives:** agent-s, ufo, ui-tars-desktop
- **Verify:** verify task end state inside the sandbox, not agent self-report
- **License:** MIT (some components source-available FSL-1.1-MIT; som lib AGPL-3.0) · **Docs:** https://github.com/trycua/cua · checked 2026-12-17

### FlaUI (`flaui`)

.NET library for Windows UI Automation (UIA2/UIA3) with full control-tree access.

- **Reach for it when:** C# Windows desktop automation/testing; UIA control inspection from .NET
- **Interface:** library
- **In → out:** window/control selectors → control actions, control properties
- **Install:** `dotnet add package FlaUI.UIA3`
- **Usage:** `using FlaUI.UIA3; var app = FlaUI.Core.Application.Launch("notepad.exe");`
- **Constraints:** headless no · GPU none · network optional · windows
  - Code-only, no recorder/reporting.
- **Gotchas:** Custom-drawn controls may not appear in UIA tree.
- **Alternatives:** pywinauto, appium
- **Verify:** assert element properties after action
- **License:** MIT · **Docs:** https://github.com/FlaUI/FlaUI · checked 2026-12-17

### Freefall (`freefall`)

Voice + screen agent for macOS that works with any model; talk, it clicks. Also an MCP server other agents can drive.

- **Reach for it when:** voice-control a Mac by speaking a task; let another agent watch/act on the macOS screen via MCP; dry-run a desktop task before letting it click
- **Interface:** desktop-app, cli, mcp
- **In → out:** spoken or typed task, screen stream → mouse/keyboard actions, spoken or written replies, replayable action log
- **Install:** `Download DMG from GitHub releases, or build from source: git clone https://github.com/walidboulanouar/freefall && make app`
- **Usage:** `freefall run --dry-run --text "search for Jev in the browser"`
- **Constraints:** headless no · GPU none · network optional · macos
  - macOS 14+ on Apple silicon for the app; Windows/Linux builds in preview.
  - Needs Screen Recording, Accessibility and Input Monitoring permissions; asks before sending, deleting, paying or entering a password. Esc twice stops.
  - Bring your own model key (OpenAI/Anthropic/Gemini/OpenRouter/local) or use the no-key Demo provider.
- **Gotchas:** Very new project (created Dec 2026); app is not Apple-notarized yet, first DMG open needs Open Anyway.; Screen + voice go to the model provider you pick unless local STT/model is configured.
- **Alternatives:** agent-desktop, peekaboo, talon-voice
- **Verify:** run the dry-run first and read the planned commands; after a live run, screenshot the target app and confirm the end state, not just the log
- **License:** MIT · **Docs:** https://github.com/walidboulanouar/freefall · checked 2026-12-17

### Hammerspoon (`hammerspoon`)

macOS desktop automation in Lua: windows, hotkeys, mouse/keyboard, app watchers, screen info.

- **Reach for it when:** script macOS window management and hotkeys; react to app/window events on macOS
- **Interface:** desktop-app, library
- **In → out:** Lua config (~/.hammerspoon/init.lua) → window moves, hotkey actions, alerts
- **Install:** `brew install --cask hammerspoon`
- **Usage:** `hs.hotkey.bind({"cmd","alt"}, "C", function() hs.alert.show("hi") end)`
- **Constraints:** headless no · GPU none · network optional · macos
  - Needs Accessibility permission for window control.
- **Gotchas:** Config errors fail silently in console; check Hammerspoon console.
- **Alternatives:** autohotkey, peekaboo, freefall
- **Verify:** reload config and trigger the hotkey; confirm window/alert
- **License:** MIT · **Docs:** https://github.com/Hammerspoon/hammerspoon · checked 2026-12-17

### Microsoft UFO (UFO2/UFO3) (`ufo`)

Microsoft desktop AgentOS: Windows UI Automation + Win32/COM + vision hybrid control; Galaxy adds multi-device orchestration.

- **Reach for it when:** agent-operate Windows desktop apps; hybrid GUI + native API automation on Windows
- **Interface:** cli, library
- **In → out:** task name/text, model API key → Windows app actions, task logs
- **Install:** `git clone https://github.com/microsoft/UFO && pip install -r requirements.txt`
- **Usage:** `python -m ufo --task excel_demo`
- **Constraints:** headless no · GPU none · network optional · windows
  - Windows 10+, Python 3.10+. Bring model key (OpenAI/Azure/Claude/Gemini/Qwen/local). Screenshots go to the model.
- **Gotchas:** UFO2 is Windows-only and in long-term support; Galaxy multi-device is active development.
- **Alternatives:** agent-s, windows-mcp, pywinauto
- **Verify:** confirm document/app state after the run; test in a VM before a real desktop
- **License:** MIT · **Docs:** https://github.com/microsoft/UFO · checked 2026-12-17

### nerd-dictation (`nerd-dictation`)

Offline Linux speech-to-text dictation using Vosk; scriptable, types into the focused app.

- **Reach for it when:** offline voice dictation on Linux; scriptable speech-to-text input
- **Interface:** cli
- **In → out:** microphone speech → typed text
- **Install:** `git clone https://github.com/ideasman42/nerd-dictation (needs Vosk model + xdotool/ydotool)`
- **Usage:** `./nerd-dictation begin --vosk-model-dir=./model`
- **Constraints:** headless no · GPU none · network none · linux
  - Dictation only, no command grammar. Accuracy depends on Vosk model size.
- **Gotchas:** Needs a downloaded Vosk model; small models mishear technical words.
- **Alternatives:** talon-voice, freefall
- **Verify:** dictate a known sentence into a text editor and compare
- **License:** GPL-3.0 · **Docs:** https://github.com/ideasman42/nerd-dictation · checked 2026-12-17

### OmniParser (`omniparser`)

Microsoft screen parser: screenshot in, interactable elements with bounding boxes and captions out, for GUI agents.

- **Reach for it when:** turn a screenshot into clickable element list; ground a vision model on UI elements
- **Interface:** library, service
- **In → out:** screenshot PNG → JSON elements: bbox + caption + id
- **Install:** `git clone https://github.com/microsoft/OmniParser && pip install -r requirements.txt`
- **Usage:** `huggingface-cli download microsoft/OmniParser-v2.0 --local-dir weights`
- **Constraints:** headless yes · GPU optional · network optional · linux, windows
  - GPU strongly recommended for the parser models. Pin v2.0.1+ (earlier server had an RCE CVE).
- **Gotchas:** Do not expose old parser server versions to a network.
- **Alternatives:** ui-tars-desktop, agent-desktop
- **Verify:** overlay returned boxes on the screenshot and eyeball alignment; click a returned id and confirm the right control responds
- **License:** MIT code; icon-detect weights AGPL-3.0, icon-caption MIT · **Docs:** https://github.com/microsoft/OmniParser · checked 2026-12-17

### OpenAdapt (`openadapt`)

Compile GUI workflows/agent runs into verified, self-healing automations with signed receipts.

- **Reach for it when:** turn a demonstrated GUI workflow into repeatable automation; verify GUI automation runs
- **Interface:** library, cli
- **In → out:** recorded workflow, screenshots → compiled automation, verification receipts
- **Install:** `See GitHub README for install (Python)`
- **Usage:** `Follow README quickstart to record/compile a workflow`
- **Constraints:** headless no · GPU none · network optional · linux, macos, windows
  - Young, fast-moving project; pin a version.
- **Gotchas:** Claims in README are the project own; verify on your workflow.
- **Alternatives:** agent-s, pyautogui, sikulix
- **Verify:** replay compiled workflow and check receipt + end state
- **License:** MIT · **Docs:** https://github.com/OpenAdaptAI/OpenAdapt · checked 2026-12-17

### Peekaboo (`peekaboo`)

macOS CLI and MCP server for screen capture, accessibility inspection and native UI automation by agents.

- **Reach for it when:** agent screenshots/inspection of macOS apps; macOS UI automation via CLI or MCP
- **Interface:** cli, mcp
- **In → out:** app/window target → screenshot, accessibility tree, UI actions
- **Install:** `brew install openclaw/tap/peekaboo  (or npx -y @steipete/peekaboo)`
- **Usage:** `peekaboo see --app Finder`
- **Constraints:** headless no · GPU none · network optional · macos
  - Needs macOS Screen Recording + Accessibility permissions. Optional visual QA via local/remote model.
- **Gotchas:** Screenshots can contain private content; handle as sensitive.
- **Alternatives:** agent-desktop, freefall
- **Verify:** capture after acting and compare; check accessibility tree for the expected element
- **License:** MIT · **Docs:** https://github.com/steipete/Peekaboo · checked 2026-12-17

### Playwright MCP (`playwright-mcp`)

Microsoft MCP server: LLMs drive a browser through Playwright accessibility snapshots, no vision model needed.

- **Reach for it when:** agent browser control via MCP; structured page snapshots instead of screenshots
- **Interface:** mcp
- **In → out:** MCP tool calls, URL → accessibility snapshot, click/type actions, screenshot
- **Install:** `npx @playwright/mcp@latest`
- **Usage:** `claude mcp add playwright npx @playwright/mcp@latest`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Downloads/uses Playwright browser builds.
- **Gotchas:** Snapshot refs change after navigation; re-snapshot.
- **Alternatives:** chrome-devtools-mcp, agent-browser, playwright
- **Verify:** snapshot after each action and assert expected text/state
- **License:** Apache-2.0 · **Docs:** https://github.com/microsoft/playwright-mcp · checked 2026-12-17

### PyAutoGUI (`pyautogui`)

Cross-platform Python mouse/keyboard/screenshot automation by coordinates and image matching.

- **Reach for it when:** script mouse and keyboard actions; find an image on screen and click it
- **Interface:** library
- **In → out:** coordinates, image file, key names → mouse/keyboard events, screenshot PNG
- **Install:** `pip install pyautogui`
- **Usage:** `import pyautogui; pyautogui.click(100, 200); pyautogui.write("hello")`
- **Constraints:** headless no · GPU none · network optional · linux, macos, windows
  - Needs a real display session. Linux needs scrot + python3-tk for screenshots; macOS needs Accessibility permission.
- **Gotchas:** Coordinate scripts break on resolution/scaling changes.; Wayland support is limited; X11 assumed on Linux.
- **Alternatives:** pywinauto, xdotool, sikulix
- **Verify:** screenshot after action; assert pixel/image or app state; set pyautogui.FAILSAFE and test corner-abort
- **License:** BSD-3-Clause · **Docs:** https://github.com/asweigart/pyautogui · checked 2026-12-17

### pywinauto (`pywinauto`)

Windows GUI automation in Python at control level via Win32 or UI Automation backends; reads real control state.

- **Reach for it when:** automate/test Windows desktop apps by control name; assert Windows control text/state
- **Interface:** library
- **In → out:** window/control selectors → control actions, control text/state
- **Install:** `pip install pywinauto`
- **Usage:** `from pywinauto import Application; app = Application(backend="uia").connect(title="Notepad")`
- **Constraints:** headless no · GPU none · network optional · windows
  - Run in same interactive session as target app; locked/disconnected RDP breaks input actions.
- **Gotchas:** Slow release pace; check Python version compatibility.
- **Alternatives:** flaui, pyautogui, windows-mcp
- **Verify:** assert control .window_text() / state after action
- **License:** BSD-3-Clause · **Docs:** https://github.com/pywinauto/pywinauto · checked 2026-12-17

### Serenade (`serenade`)

Natural-language voice coding: semantic edit commands across editors and web apps; local or cloud processing.

- **Reach for it when:** voice-code with semantic commands; dictate and edit code by voice
- **Interface:** desktop-app
- **In → out:** voice commands → editor actions, dictated code
- **Install:** `Download from serenade.ai`
- **Usage:** `Install app + editor plugin, speak "add function" style commands`
- **Constraints:** headless no · GPU none · network optional · linux, macos, windows
  - Can process locally for privacy.
- **Gotchas:** Original project effectively unmaintained since 2024; check plugin compatibility first.
- **Alternatives:** talon-voice, nerd-dictation
- **Verify:** speak a command in a scratch file and check the edit
- **License:** Apache-2.0 · **Docs:** https://github.com/serenadeai/serenade · checked 2026-12-17

### Shizuku (`shizuku`)

Privilege bridge on Android: a service started via ADB (wireless debugging) or root lets authorized normal apps call system APIs with ADB/root privileges through Binder, without rooting the phone. It is the permission layer other phone-control tools build on; by itself it does not drive apps.

- **Reach for it when:** give an Android app ADB-level system API access without root; enable phone-control tools that require Shizuku; run privileged Android operations from a normal app or terminal (rish)
- **Interface:** service, library
- **In → out:** ADB/wireless-debugging or root start, per-app authorization → system API access for authorized apps, rish shell in terminal apps
- **Install:** `Install the Shizuku app from Google Play or the RikkaApps/Shizuku GitHub release, then start it via wireless debugging (Android 11+), computer ADB, or root`
- **Usage:** `Open Shizuku, tap Start via Wireless debugging and pair once; then authorize the requesting app in Shizuku when it asks`
- **Constraints:** headless no · GPU none · network optional · android
  - Android 7.0+; wireless-debugging start needs Android 11+ and Wi-Fi for pairing; older Android needs computer ADB or root.
  - Non-root start does not survive reboot: restart Shizuku after each reboot (root/Sui can auto-start).
  - ADB-mode privileges are the shell (uid 2000) set, not full root; check uid/permissions before calling an API.
- **Gotchas:** Only apps built on the Shizuku API can use it; authorizing an app grants it shell-level power, so authorize only apps you trust.; Hidden-API limits on Android 9+ still apply to client apps; some OEM ROMs kill the service in background.
- **Alternatives:** androidctl, agent-vscreen, appium
- **Verify:** Shizuku home screen shows the service running (adb or root) and the target app under Authorized applications; the dependent tool (e.g. AndroidCtl Gateway or Agent-VScreen Grant) reports executor/permission attached
- **License:** Apache-2.0 (launcher icon and Shizuku name/package use restricted) · **Docs:** https://github.com/RikkaApps/Shizuku · checked 2026-12-17

### SikuliX (`sikulix`)

Image-based GUI automation: find a picture on screen and click/type; Java/Jython scripting.

- **Reach for it when:** automate an app that exposes no accessibility tree; visual find-and-click automation
- **Interface:** cli, library, desktop-app
- **In → out:** target image PNG, script → click/type actions, match score
- **Install:** `Download SikuliX jar from GitHub releases (needs Java)`
- **Usage:** `java -jar sikulixide.jar -r script.sikuli`
- **Constraints:** headless no · GPU none · network optional · linux, macos, windows
  - Needs Java and a real display.
- **Gotchas:** Repo archived, development paused at 2.0.5-era; theme/scaling changes break matches.
- **Alternatives:** pyautogui, omniparser
- **Verify:** log match score; screenshot after click
- **License:** MIT · **Docs:** https://github.com/RaiMan/SikuliX1 · checked 2026-12-17

### Skyvern (`skyvern`)

Vision-based browser workflow automation with a no-code builder; targets sites that break selector scripts.

- **Reach for it when:** automate a web workflow across changing sites; no-code browser workflow with AI steps
- **Interface:** service, library, cli
- **In → out:** workflow definition, starting URL → completed workflow, run recording/logs
- **Install:** `pip install "skyvern[all]" && skyvern quickstart`
- **Usage:** `skyvern quickstart  # local UI + server on SQLite`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Self-host or cloud. Vision + LLM per step, so runs cost model calls.
- **Gotchas:** AGPL-3.0: modifying and offering over a network triggers source obligations.
- **Alternatives:** browser-use, stagehand
- **Verify:** check run output values, not just workflow status; re-run on a changed page layout to confirm it adapts
- **License:** AGPL-3.0 · **Docs:** https://github.com/Skyvern-AI/skyvern · checked 2026-12-17

### Stagehand (`stagehand`)

Browserbase SDK mixing deterministic browser code with natural-language act/extract/observe steps.

- **Reach for it when:** AI steps inside your own browser automation code; extract schema-typed data from a site
- **Interface:** library, cli
- **In → out:** URL + code + natural-language step → page actions, structured extracted data
- **Install:** `npm install @browserbasehq/stagehand  (Python: pip install stagehand)`
- **Usage:** `await stagehand.act("click the login button")`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Local runs need Chrome installed, or use Browserbase cloud. Any major model.
- **Gotchas:** v4 API differs from older Playwright-based tutorials; check version in docs.
- **Alternatives:** browser-use, playwright, skyvern
- **Verify:** validate extracted data against your schema; assert page state after act(), do not trust the step result alone
- **License:** MIT · **Docs:** https://github.com/browserbase/stagehand · checked 2026-12-17

### Talon Voice (`talon-voice`)

Hands-free computer control by voice, noise (pop/hiss) and eye tracking; Python-scriptable command grammar.

- **Reach for it when:** full hands-free computer control; voice coding with a spoken grammar
- **Interface:** desktop-app
- **In → out:** voice commands, eye tracking, mouth noises → mouse/keyboard actions, dictated text
- **Install:** `Download from talonvoice.com; add community command set from GitHub`
- **Usage:** `Install Talon + community user files, then speak commands`
- **Constraints:** headless no · GPU none · network none · linux, macos, windows
  - Closed-source app; Linux is X11 only. Steep learning curve, powerful once learned.
- **Gotchas:** Main speech model is English-focused.
- **Alternatives:** freefall, nerd-dictation, serenade
- **Verify:** speak a command and confirm cursor/text result in a test editor
- **License:** Proprietary (free to use; community command set MIT) · **Docs:** https://talonvoice.com · checked 2026-12-17

### UI-TARS Desktop (`ui-tars-desktop`)

ByteDance multimodal agent app: model screenshots the desktop/browser and issues clicks and keystrokes.

- **Reach for it when:** local desktop agent with open model weights; self-hosted computer-use model + app
- **Interface:** desktop-app
- **In → out:** task text, model endpoint → desktop/browser actions
- **Install:** `Download desktop app from GitHub releases; serve UI-TARS weights (e.g. vLLM) as endpoint`
- **Usage:** `Configure model endpoint in app, type task, watch it act`
- **Constraints:** headless no · GPU none · network optional · macos, windows
  - Needs UI-TARS/Doubao-family endpoint; frontier chat models cannot drive it.
- **Gotchas:** Repo archived Nov 2026; do not start new work expecting updates.
- **Alternatives:** agent-s, cua, freefall
- **Verify:** supervise first runs; screenshot end state
- **License:** Apache-2.0 · **Docs:** https://github.com/bytedance/UI-TARS-desktop · checked 2026-12-17

### Windows-MCP (`windows-mcp`)

Lightweight MCP server for computer use on Windows: files, apps and UI interaction for agents.

- **Reach for it when:** give an MCP agent control of a Windows desktop; Windows UI actions from Claude/Codex-like clients
- **Interface:** mcp, cli
- **In → out:** MCP tool calls → UI snapshot, click/type/app actions
- **Install:** `uvx windows-mcp serve`
- **Usage:** `uvx windows-mcp serve --transport streamable-http --host localhost --port 8000`
- **Constraints:** headless no · GPU none · network optional · windows
  - Runs with the logged-in desktop session; bind localhost unless you mean to expose it.
- **Gotchas:** Anyone who can reach the MCP port can drive the desktop; keep it local/authenticated.
- **Alternatives:** agent-desktop, ufo, pywinauto
- **Verify:** snapshot after action; confirm app state
- **License:** MIT · **Docs:** https://github.com/CursorTouch/Windows-MCP · checked 2026-12-17

### xdotool (`xdotool`)

Linux X11 CLI: fake keyboard/mouse input, window search/activate/move, screenshots via X.

- **Reach for it when:** script X11 keyboard/mouse/window actions; activate and type into a Linux window from shell
- **Interface:** cli
- **In → out:** window query, key/text → X11 input events, window ids
- **Install:** `sudo apt install xdotool`
- **Usage:** `xdotool search --name "Firefox" windowactivate --sync key ctrl+t`
- **Constraints:** headless no · GPU none · network optional · linux
  - X11 only; on Wayland use ydotool (uinput) or compositor tools.
- **Gotchas:** Does nothing useful in a Wayland session.
- **Alternatives:** pyautogui, ydotool
- **Verify:** xdotool getactivewindow getwindowname after activating
- **License:** BSD-3-Clause · **Docs:** https://github.com/jordansissel/xdotool · checked 2026-12-17

### ydotool (`ydotool`)

Linux input automation via uinput kernel device; works on Wayland where xdotool cannot.

- **Reach for it when:** type/click on Wayland Linux; kernel-level fake input from shell
- **Interface:** cli
- **In → out:** key codes, text → uinput keyboard/mouse events
- **Install:** `sudo apt install ydotool`
- **Usage:** `ydotool type "hello"`
- **Constraints:** headless no · GPU none · network optional · linux
  - Needs ydotoold daemon and uinput permission (often root or udev rule).
- **Gotchas:** Granting uinput access is effectively full input control; scope permissions.
- **Alternatives:** xdotool, pyautogui
- **Verify:** type into a test field and read it back/screenshot
- **License:** AGPL-3.0 · **Docs:** https://github.com/ReimuNotMoe/ydotool · checked 2026-12-17
