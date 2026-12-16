<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Code & Development

Search, lint, format, test, build, package code.

**Intents:** search a codebase; lint/format/typecheck; run tests; build or package an app

| Tool | In → out | Interface |
|---|---|---|
| Biome (`biome`) | JS/TS/JSON/CSS files → lint report, formatted code | cli |
| Cargo (`cargo`) | Rust project/crate name → binaries, test report | cli |
| Docker (`docker`) | Dockerfile/image → running container, image | cli, service |
| ESLint (`eslint`) | JS/TS files + config → lint report | cli, library |
| fd (`fd`) | name pattern → file paths | cli |
| Git (`git`) | repo + commands → commits, diffs, history | cli |
| GitHub CLI (gh) (`gh`) | repo/PR/issue refs → PRs, CI status, JSON | cli |
| Playwright Test (`playwright-test`) | test specs + app URL → test report, traces/screenshots | cli, library |
| Prettier (`prettier`) | source files → formatted files | cli, library |
| pytest (`pytest`) | test files → pass/fail report | cli, library |
| ripgrep (rg) (`ripgrep`) | pattern + path → matching lines/files | cli |
| Ruff (`ruff`) | Python files → lint report, formatted code | cli |
| uv (`uv`) | package/project → venv, installed tools | cli |
| Vite (`vite`) | frontend source → dev server, production bundle | cli, library |
| Vitest (`vitest`) | test files → pass/fail report | cli, library |

### Biome (`biome`)

Fast JS/TS/JSON/CSS linter+formatter in one Rust binary.

- **Reach for it when:** lint+format JS/TS in one fast tool
- **Interface:** cli
- **In → out:** JS/TS/JSON/CSS files → lint report, formatted code
- **Install:** `npm i -D @biomejs/biome`
- **Usage:** `npx biome check --write .`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** eslint, prettier
- **Verify:** biome check exits 0
- **License:** MIT OR Apache-2.0 · **Docs:** https://biomejs.dev/ · checked 2026-12-16

### Cargo (`cargo`)

Rust build/package/test tool; also installs Rust CLIs (cargo install).

- **Reach for it when:** build/test Rust; install Rust CLI tools
- **Interface:** cli
- **In → out:** Rust project/crate name → binaries, test report
- **Install:** `rustup (rustup.rs)`
- **Usage:** `cargo test --release`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** go (toolchain)
- **Verify:** cargo test count and failures named; binary runs --version
- **License:** MIT OR Apache-2.0 · **Docs:** https://doc.rust-lang.org/cargo/ · checked 2026-12-16

### Docker (`docker`)

Containers: build images, run services identically anywhere. (See also infra.)

- **Reach for it when:** containerize an app; run a service dependency locally
- **Interface:** cli, service
- **In → out:** Dockerfile/image → running container, image
- **Install:** `docs.docker.com/get-docker`
- **Usage:** `docker run --rm hello-world`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Docker Desktop licensing differs from the open engine on Linux.
- **Alternatives:** podman
- **Verify:** container health/logs, not just 'started'
- **License:** Apache-2.0 (engine; Desktop terms differ) · **Docs:** https://docs.docker.com/ · checked 2026-12-16

### ESLint (`eslint`)

JavaScript/TypeScript linter with huge rule/plugin ecosystem.

- **Reach for it when:** lint JS/TS
- **Interface:** cli, library
- **In → out:** JS/TS files + config → lint report
- **Install:** `npm i -D eslint`
- **Usage:** `npx eslint .`
- **Constraints:** headless yes · GPU none · network none · node
- **Alternatives:** biome
- **Verify:** exit 0; config actually loaded (deliberate error is caught)
- **License:** MIT · **Docs:** https://eslint.org/ · checked 2026-12-16

### fd (`fd`)

Fast friendly find: file search by name/pattern respecting .gitignore.

- **Reach for it when:** find files by name fast; list project files ignoring junk
- **Interface:** cli
- **In → out:** name pattern → file paths
- **Install:** `apt install fd-find (binary fdfind) or brew install fd`
- **Usage:** `fd -e rs src/`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Debian/Ubuntu package binary is fdfind.
- **Alternatives:** ripgrep
- **Verify:** known file is listed; count matches expectations
- **License:** MIT OR Apache-2.0 · **Docs:** https://github.com/sharkdp/fd · checked 2026-12-16

### Git (`git`)

Version control; also the agent's diff/log/blame inspection tool.

- **Reach for it when:** version control; inspect history/diffs/blame
- **Interface:** cli
- **In → out:** repo + commands → commits, diffs, history
- **Install:** `apt install git`
- **Usage:** `git log --oneline -10`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** jujutsu
- **Verify:** git status clean/dirty as expected; diff reviewed before commit
- **License:** GPL-2.0 · **Docs:** https://git-scm.com/ · checked 2026-12-16

### GitHub CLI (gh) (`gh`)

GitHub from terminal: PRs, issues, CI runs, releases, API.

- **Reach for it when:** manage PRs/issues/CI without browser; query GitHub API
- **Interface:** cli
- **In → out:** repo/PR/issue refs → PRs, CI status, JSON
- **Install:** `apt install gh (or brew install gh)`
- **Usage:** `gh run list --limit 5`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Needs gh auth login; verdicts from run record JSON, not piped watch exit codes.
- **Alternatives:** git
- **Verify:** gh auth status ok; run conclusion read from --json conclusion
- **License:** MIT · **Docs:** https://cli.github.com/ · checked 2026-12-16

### Playwright Test (`playwright-test`)

E2E test runner on Playwright: traces, screenshots, parallel browsers.

- **Reach for it when:** end-to-end web tests; visual regression screenshots
- **Interface:** cli, library
- **In → out:** test specs + app URL → test report, traces/screenshots
- **Install:** `npm i -D @playwright/test`
- **Usage:** `npx playwright test`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** cypress, vitest
- **Verify:** tests actually ran (count) and trace opens on failure
- **License:** Apache-2.0 · **Docs:** https://playwright.dev/docs/intro · checked 2026-12-16

### Prettier (`prettier`)

Opinionated formatter for JS/TS/CSS/HTML/JSON/Markdown/YAML.

- **Reach for it when:** format web code/docs consistently
- **Interface:** cli, library
- **In → out:** source files → formatted files
- **Install:** `npm i -D prettier`
- **Usage:** `npx prettier --write .`
- **Constraints:** headless yes · GPU none · network none · node
- **Alternatives:** biome
- **Verify:** prettier --check . passes in CI
- **License:** MIT · **Docs:** https://prettier.io/ · checked 2026-12-16

### pytest (`pytest`)

Python test runner: fixtures, parametrize, plugins.

- **Reach for it when:** run/write Python tests
- **Interface:** cli, library
- **In → out:** test files → pass/fail report
- **Install:** `pip install pytest`
- **Usage:** `pytest -q`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
- **Alternatives:** unittest (stdlib)
- **Verify:** collected count > 0 and failures named; a deliberately broken assert fails
- **License:** MIT · **Docs:** https://docs.pytest.org/ · checked 2026-12-16

### ripgrep (rg) (`ripgrep`)

Fast recursive regex search respecting .gitignore; the agent's codebase eyes.

- **Reach for it when:** find code/text across a repo fast; search ignoring build artifacts by default
- **Interface:** cli
- **In → out:** pattern + path → matching lines/files
- **Install:** `apt install ripgrep (or brew install ripgrep)`
- **Usage:** `rg -n 'TODO|FIXME' src/`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Skips hidden/binary/ignored by default; rg -uuu disables filtering.
- **Alternatives:** grep, fd
- **Verify:** known string in a known file is found; exit 1 means no matches, not error
- **License:** MIT OR Unlicense · **Docs:** https://github.com/BurntSushi/ripgrep · checked 2026-12-16

### Ruff (`ruff`)

Very fast Python linter + formatter (replaces flake8/isort/black in many setups).

- **Reach for it when:** lint/format Python fast
- **Interface:** cli
- **In → out:** Python files → lint report, formatted code
- **Install:** `pip install ruff`
- **Usage:** `ruff check . && ruff format .`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** black, flake8
- **Verify:** ruff check exits 0; format --check in CI
- **License:** MIT · **Docs:** https://docs.astral.sh/ruff/ · checked 2026-12-16

### uv (`uv`)

Very fast Python package/project manager; pip/venv replacement, tool runner (uvx).

- **Reach for it when:** install Python packages fast; run Python tools without installing (uvx); manage Python project/venv
- **Interface:** cli
- **In → out:** package/project → venv, installed tools
- **Install:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Usage:** `uvx ruff check .`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** pip, poetry
- **Verify:** uv run python -c 'import sys; print(sys.version)' in the project venv
- **License:** MIT OR Apache-2.0 · **Docs:** https://docs.astral.sh/uv/ · checked 2026-12-16

### Vite (`vite`)

Frontend dev server + build tool; instant HMR, Rollup production builds.

- **Reach for it when:** serve/build a frontend app; scaffold a web project
- **Interface:** cli, library
- **In → out:** frontend source → dev server, production bundle
- **Install:** `npm create vite@latest (or npm i -D vite)`
- **Usage:** `npx vite build`
- **Constraints:** headless yes · GPU none · network optional · node
- **Alternatives:** webpack, esbuild
- **Verify:** build output exists; preview server serves it with no console errors
- **License:** MIT · **Docs:** https://vite.dev/ · checked 2026-12-16

### Vitest (`vitest`)

Fast Vite-native unit test runner for JS/TS.

- **Reach for it when:** unit test JS/TS
- **Interface:** cli, library
- **In → out:** test files → pass/fail report
- **Install:** `npm i -D vitest`
- **Usage:** `npx vitest run`
- **Constraints:** headless yes · GPU none · network none · node
- **Alternatives:** jest, playwright-test
- **Verify:** run mode (not watch) in CI; count > 0
- **License:** MIT · **Docs:** https://vitest.dev/ · checked 2026-12-16
