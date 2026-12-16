<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Security

Secret scanning, dependency audit, TLS, password hashing.

**Intents:** scan for leaked secrets; audit dependencies; hash passwords / encrypt; check TLS or headers

| Tool | In → out | Interface |
|---|---|---|
| age (`age`) | file + recipient key → encrypted file | cli, library |
| Argon2 (password hashing) (`argon2`) | password → password hash | library, cli |
| gitleaks (`gitleaks`) | git repo/files → findings report | cli |
| GnuPG (`gpg`) | file + keys → encrypted/signed file | cli |
| mkcert (`mkcert`) | hostnames → cert + key files | cli |
| OpenSSL (`openssl`) | certs/keys/data → certs, hashes, TLS report | cli, library |
| OSV-Scanner (`osv-scanner`) | lockfiles/manifests → vulnerability findings | cli |
| Semgrep (`semgrep`) | source code + rules → findings | cli |
| Trivy (`trivy`) | image/filesystem/repo → vulnerability report | cli |
| TruffleHog (`trufflehog`) | repo/files/buckets → verified findings | cli |

### age (`age`)

Simple modern file encryption; small keys, no config swamp.

- **Reach for it when:** encrypt a file for a recipient; encrypt backups/secrets at rest
- **Interface:** cli, library
- **In → out:** file + recipient key → encrypted file
- **Install:** `apt install age (or brew install age)`
- **Usage:** `age -r age1... -o secret.txt.age secret.txt`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** gpg
- **Verify:** decrypt round-trip with the identity key; wrong key fails
- **License:** BSD-3-Clause · **Docs:** https://age-encryption.org/ · checked 2026-12-16

### Argon2 (password hashing) (`argon2`)

Password hashing standard; use via your language's maintained binding (argon2-cffi, etc.).

- **Reach for it when:** hash passwords for storage
- **Interface:** library, cli
- **In → out:** password → password hash
- **Install:** `pip install argon2-cffi (Python)`
- **Usage:** `from argon2 import PasswordHasher; PasswordHasher().hash('pw')`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - Never invent password storage; use the binding's defaults and verify API.
- **Alternatives:** bcrypt
- **Verify:** verify() accepts right password, rejects wrong; hashes differ per call (salt)
- **License:** CC0 / Apache-2.0 · **Docs:** https://github.com/P-H-C/phc-winner-argon2 · checked 2026-12-16

### gitleaks (`gitleaks`)

Scan repos/files for leaked secrets and credentials.

- **Reach for it when:** scan a repo for leaked secrets; pre-commit/CI secret gate
- **Interface:** cli
- **In → out:** git repo/files → findings report
- **Install:** `brew install gitleaks (or release binary)`
- **Usage:** `gitleaks git -v .`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** trufflehog
- **Verify:** planted fake secret in a test repo is caught; clean repo exits 0
- **License:** MIT · **Docs:** https://github.com/gitleaks/gitleaks · checked 2026-12-16

### GnuPG (`gpg`)

OpenPGP encryption/signing; keys, signatures, email/file crypto.

- **Reach for it when:** sign/verify releases; encrypt files with OpenPGP
- **Interface:** cli
- **In → out:** file + keys → encrypted/signed file
- **Install:** `apt install gnupg`
- **Usage:** `gpg --encrypt --recipient user@example.com file.txt`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** age
- **Verify:** verify signature / decrypt round-trip
- **License:** GPL-3.0 · **Docs:** https://gnupg.org/ · checked 2026-12-16

### mkcert (`mkcert`)

Locally-trusted dev HTTPS certificates in one command.

- **Reach for it when:** HTTPS on localhost for dev
- **Interface:** cli
- **In → out:** hostnames → cert + key files
- **Install:** `brew install mkcert`
- **Usage:** `mkcert localhost 127.0.0.1`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Installs a local CA into trust stores (mkcert -install) — dev machines only.
- **Alternatives:** openssl, caddy
- **Verify:** browser/curl trusts https://localhost without warnings
- **License:** BSD-3-Clause · **Docs:** https://github.com/FiloSottile/mkcert · checked 2026-12-16

### OpenSSL (`openssl`)

TLS/crypto toolkit CLI: certs, keys, hashing, s_client debugging.

- **Reach for it when:** inspect/generate certificates and keys; debug a TLS endpoint; hash/encrypt data
- **Interface:** cli, library
- **In → out:** certs/keys/data → certs, hashes, TLS report
- **Install:** `apt install openssl (usually preinstalled)`
- **Usage:** `openssl s_client -connect example.com:443 -servername example.com`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** mkcert
- **Verify:** cert dates/SANs read back with x509 -text; chain verifies
- **License:** Apache-2.0 · **Docs:** https://www.openssl.org/ · checked 2026-12-16

### OSV-Scanner (`osv-scanner`)

Dependency vulnerability scanner against the OSV database (Google).

- **Reach for it when:** audit project dependencies for known CVEs
- **Interface:** cli
- **In → out:** lockfiles/manifests → vulnerability findings
- **Install:** `brew install osv-scanner`
- **Usage:** `osv-scanner scan source -r .`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Sends package names/versions to OSV by default; offline DB option exists.
- **Alternatives:** trivy
- **Verify:** known-vulnerable pinned dep is flagged; clean lockfile exits 0
- **License:** Apache-2.0 · **Docs:** https://google.github.io/osv-scanner/ · checked 2026-12-16

### Semgrep (`semgrep`)

Static analysis with pattern rules: security and correctness checks across languages.

- **Reach for it when:** custom code pattern/security rules; SAST in CI
- **Interface:** cli
- **In → out:** source code + rules → findings
- **Install:** `pip install semgrep`
- **Usage:** `semgrep scan --config auto`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** codeql
- **Verify:** rule catches a planted vulnerable snippet
- **License:** LGPL-2.1 (engine) · **Docs:** https://semgrep.dev/ · checked 2026-12-16

### Trivy (`trivy`)

Vulnerability/misconfig/secret scanner for images, filesystems, IaC, SBOM.

- **Reach for it when:** scan container image for CVEs; audit dependencies/IaC
- **Interface:** cli
- **In → out:** image/filesystem/repo → vulnerability report
- **Install:** `brew install trivy (or aquasecurity.github.io/trivy)`
- **Usage:** `trivy image nginx:latest`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Downloads vulnerability DB on first run.
- **Alternatives:** grype, semgrep
- **Verify:** known-vulnerable old image reports CVEs; exit code gate set in CI
- **License:** Apache-2.0 · **Docs:** https://trivy.dev/ · checked 2026-12-16

### TruffleHog (`trufflehog`)

Secret scanning with live verification of found credentials.

- **Reach for it when:** find and verify leaked credentials
- **Interface:** cli
- **In → out:** repo/files/buckets → verified findings
- **Install:** `brew install trufflehog`
- **Usage:** `trufflehog git file://. --only-verified`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - Verification makes network calls to providers — know that before running on sensitive repos.
- **Alternatives:** gitleaks
- **Verify:** known test credential flagged; verified vs unverified separated
- **License:** AGPL-3.0 · **Docs:** https://github.com/trufflesecurity/trufflehog · checked 2026-12-16
