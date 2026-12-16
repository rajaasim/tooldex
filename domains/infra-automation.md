<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Infra & Automation

Containers, CI, deployment, scheduling, file sync.

**Intents:** containerize or run services; CI/CD pipeline; deploy or provision a server; automate shell/file tasks

| Tool | In → out | Interface |
|---|---|---|
| Ansible (`ansible`) | playbook YAML + inventory → configured hosts | cli |
| Caddy (`caddy`) | Caddyfile → HTTPS site/proxy | cli, service |
| cron / systemd timers (`cron`) | crontab/timer unit → scheduled runs | cli, service |
| Docker Compose (`docker-compose`) | compose.yaml → running services | cli |
| Helm (`helm`) | chart + values.yaml → Kubernetes release/manifests | cli |
| Kubernetes (kubectl) (`kubernetes`) | YAML manifests → running workloads | cli, service |
| nginx (`nginx`) | nginx.conf → HTTP site/proxy | cli, service |
| Podman (`podman`) | image/Containerfile → running container | cli |
| rclone (`rclone`) | files + remote config → synced remote files | cli |
| rsync (`rsync`) | source tree → synced tree | cli |
| systemd (`systemd`) | unit files → running services, journal logs | cli, service |
| Tailscale (`tailscale`) | account + devices → private mesh IPs | cli, service |
| Terraform / OpenTofu (`terraform`) | .tf config + state → provisioned resources, plan diff | cli |
| WireGuard (`wireguard`) | keypairs + peer config → VPN tunnel | cli, service |

### Ansible (`ansible`)

Agentless server automation over SSH from YAML playbooks.

- **Reach for it when:** provision/configure servers repeatably; fleet config over SSH
- **Interface:** cli
- **In → out:** playbook YAML + inventory → configured hosts
- **Install:** `pip install ansible`
- **Usage:** `ansible-playbook -i inventory site.yml --check`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - --check dry-run first on anything shared/production.
- **Alternatives:** terraform
- **Verify:** second run reports no changes (idempotent)
- **License:** GPL-3.0 · **Docs:** https://docs.ansible.com/ · checked 2026-12-16

### Caddy (`caddy`)

Web server/reverse proxy with automatic HTTPS (Let's Encrypt) by default.

- **Reach for it when:** HTTPS reverse proxy with zero cert chores; serve static site with TLS
- **Interface:** cli, service
- **In → out:** Caddyfile → HTTPS site/proxy
- **Install:** `apt install caddy (or caddyserver.com download)`
- **Usage:** `caddy reverse-proxy --from example.com --to localhost:8080`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Automatic HTTPS needs DNS pointing at the box and ports 80/443 reachable.
- **Alternatives:** nginx, traefik
- **Verify:** curl -I https://domain returns 200 with valid cert dates
- **License:** Apache-2.0 · **Docs:** https://caddyserver.com/ · checked 2026-12-16

### cron / systemd timers (`cron`)

Scheduled jobs on a server. Timers preferred where systemd exists (logs, dependencies).

- **Reach for it when:** run a job on a schedule
- **Interface:** cli, service
- **In → out:** crontab/timer unit → scheduled runs
- **Install:** `preinstalled on Linux`
- **Usage:** `crontab -l`
- **Constraints:** headless yes · GPU none · network none · linux
  - Cron environment is minimal: absolute paths, no shell profile. Log output somewhere.
- **Alternatives:** systemd
- **Verify:** job's log/output file timestamps advance on schedule
- **License:** GPL (varies) · **Docs:** https://man7.org/linux/man-pages/man5/crontab.5.html · checked 2026-12-16

### Docker Compose (`docker-compose`)

Multi-container apps from one YAML file; local stacks and small deploys.

- **Reach for it when:** run a multi-service stack locally; small single-server deploy
- **Interface:** cli
- **In → out:** compose.yaml → running services
- **Install:** `ships with Docker (docker compose)`
- **Usage:** `docker compose up -d`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - restart: always revives stacks on daemon restart — know it before debugging 'mystery' services.
- **Alternatives:** kubernetes
- **Verify:** docker compose ps healthy + each service answers its health endpoint
- **License:** Apache-2.0 · **Docs:** https://docs.docker.com/compose/ · checked 2026-12-16

### Helm (`helm`)

Kubernetes package manager: charts + values to releases.

- **Reach for it when:** install/upgrade packaged apps on Kubernetes
- **Interface:** cli
- **In → out:** chart + values.yaml → Kubernetes release/manifests
- **Install:** `brew install helm`
- **Usage:** `helm install myredis ./redis -f myvalues.yaml`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** kubernetes, kustomize
- **Verify:** helm status + pods Ready; helm template diff reviewed before upgrade
- **License:** Apache-2.0 · **Docs:** https://helm.sh/ · checked 2026-12-16

### Kubernetes (kubectl) (`kubernetes`)

Container orchestration at scale; kubectl drives clusters.

- **Reach for it when:** orchestrate containers across machines; inspect/debug cluster workloads
- **Interface:** cli, service
- **In → out:** YAML manifests → running workloads
- **Install:** `kubernetes.io/docs/tasks/tools`
- **Usage:** `kubectl get pods -A`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - Overkill for one server; Compose/systemd first until scale proves otherwise.
- **Alternatives:** docker-compose, systemd
- **Verify:** pods Ready and service endpoints answer; rollout status complete
- **License:** Apache-2.0 · **Docs:** https://kubernetes.io/ · checked 2026-12-16

### nginx (`nginx`)

Web server/reverse proxy/load balancer; config-heavy, battle-tested.

- **Reach for it when:** reverse proxy / static serving at scale; load balancing
- **Interface:** cli, service
- **In → out:** nginx.conf → HTTP site/proxy
- **Install:** `apt install nginx`
- **Usage:** `nginx -t && systemctl reload nginx`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** caddy, traefik
- **Verify:** nginx -t ok before reload; curl through the proxy
- **License:** BSD-2-Clause · **Docs:** https://nginx.org/ · checked 2026-12-16

### Podman (`podman`)

Daemonless containers, Docker-compatible CLI; rootless by default.

- **Reach for it when:** run containers without a daemon/root
- **Interface:** cli
- **In → out:** image/Containerfile → running container
- **Install:** `apt install podman`
- **Usage:** `podman run --rm hello-world`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
- **Alternatives:** docker
- **Verify:** container logs/health; podman ps shows it
- **License:** Apache-2.0 · **Docs:** https://podman.io/ · checked 2026-12-16

### rclone (`rclone`)

Sync files to/from cloud storage (S3, Drive, R2, B2...) with one CLI.

- **Reach for it when:** backup/sync to object storage; migrate between clouds
- **Interface:** cli
- **In → out:** files + remote config → synced remote files
- **Install:** `curl https://rclone.org/install.sh | bash`
- **Usage:** `rclone sync ./backup remote:bucket/backup`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** rsync
- **Verify:** rclone check source remote: reports no differences
- **License:** MIT · **Docs:** https://rclone.org/ · checked 2026-12-16

### rsync (`rsync`)

Delta file sync local/SSH; deploys, backups, mirroring.

- **Reach for it when:** sync files/tree to a server; incremental backup copy
- **Interface:** cli
- **In → out:** source tree → synced tree
- **Install:** `apt install rsync`
- **Usage:** `rsync -avz --delete ./dist/ user@host:/srv/app/`
- **Constraints:** headless yes · GPU none · network optional · linux, macos, windows
  - --delete mirrors deletions too — dry-run -n first on anything precious.
- **Alternatives:** rclone, scp
- **Verify:** second run transfers ~nothing; file counts match
- **License:** GPL-3.0 · **Docs:** https://rsync.samba.org/ · checked 2026-12-16

### systemd (`systemd`)

Linux init/service manager: units, timers, journal logs. The single-server default.

- **Reach for it when:** run a service on a Linux server; scheduled jobs (timers); read service logs
- **Interface:** cli, service
- **In → out:** unit files → running services, journal logs
- **Install:** `preinstalled on most Linux distros`
- **Usage:** `systemctl status myservice`
- **Constraints:** headless yes · GPU none · network none · linux
- **Alternatives:** docker-compose, cron
- **Verify:** systemctl is-active + journalctl shows clean start; enabled at boot if required
- **License:** LGPL-2.1+ · **Docs:** https://systemd.io/ · checked 2026-12-16

### Tailscale (`tailscale`)

WireGuard mesh VPN: private IPs/SSH between your machines, NAT traversal handled.

- **Reach for it when:** private network between servers/devices; SSH to boxes without public exposure
- **Interface:** cli, service
- **In → out:** account + devices → private mesh IPs
- **Install:** `curl -fsSL https://tailscale.com/install.sh | sh`
- **Usage:** `tailscale status`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** wireguard
- **Verify:** tailscale ping peer; SSH via tailnet IP works
- **License:** BSD-3-Clause (client); service proprietary · **Docs:** https://tailscale.com/ · checked 2026-12-16

### Terraform / OpenTofu (`terraform`)

Infrastructure as code: plan/apply cloud resources with state.

- **Reach for it when:** provision cloud infra as code; review infra changes as a plan
- **Interface:** cli
- **In → out:** .tf config + state → provisioned resources, plan diff
- **Install:** `developer.hashicorp.com/terraform/install (or OpenTofu)`
- **Usage:** `terraform plan`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
  - State file is critical; remote state + locking for teams. OpenTofu is the open fork.
- **Alternatives:** ansible, pulumi
- **Verify:** plan shows only intended changes; apply output matches plan
- **License:** BUSL-1.1 (Terraform); MPL-2.0 (OpenTofu) · **Docs:** https://developer.hashicorp.com/terraform · checked 2026-12-16

### WireGuard (`wireguard`)

Fast modern VPN protocol; manual keys/peers, no service dependency.

- **Reach for it when:** self-hosted VPN tunnel; site-to-site private link
- **Interface:** cli, service
- **In → out:** keypairs + peer config → VPN tunnel
- **Install:** `apt install wireguard`
- **Usage:** `wg-quick up wg0`
- **Constraints:** headless yes · GPU none · network required · linux, macos, windows
- **Alternatives:** tailscale
- **Verify:** wg show handshake recent; ping peer tunnel IP
- **License:** GPL-2.0 · **Docs:** https://www.wireguard.com/ · checked 2026-12-16
