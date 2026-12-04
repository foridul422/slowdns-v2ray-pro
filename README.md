# SlowDNS + V2Ray Pro Manager

> **✦ Script by Foridul ✦** — All-in-One SlowDNS (`dnstt`) + V2Ray (`Xray-core`) Terminal Manager & Universal Ubuntu / Debian Installer.

## One-Line Install

Run as `root` on any fresh **Ubuntu (20.04 / 22.04 / 24.04 / 25.x+)** or **Debian (10 / 11 / 12 / 13+)** VPS (`amd64` & `arm64`):

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/foridul422/slowdns-v2ray-pro/main/install-slowdns-v2ray.sh)
```

Open the interactive dashboard anytime:

```bash
menu
```

## Key Features

- **Direct NS Domain Setup + Auto DNS Check:** Prompts directly for your SlowDNS NS Domain and automatically verifies both `NS` and `A` records (with clear English diagnostics if misconfigured).
- **User Management & Quotas:** Create, list, renew, enable/disable, edit protocol (`VLESS` / `VMess` / `Both`), set GB quotas, reset traffic, regenerate UUID, QR codes, and auto-disable expired or over-quota users.
- **Live Traffic & Online Users:** Real-time per-user traffic & online session tracking via Xray `StatsService` API (`127.0.0.1:10085`), persisted every 5 minutes with cross-process `fcntl` file locking.
- **Port Manager:** View and change SlowDNS UDP port, V2Ray main TCP port, internal fallback ports (`10001–10003`), and Stats API port (`10085`) with live conflict guards, SSH port protection, auto-rollback, UDP 53 `iptables` NAT redirect toggle, SlowDNS-only (`127.0.0.1`) bind toggle, and automatic UFW rule sync.
- **SlowDNS Performance Boost (3 Profiles):** One-click switch between **Normal** (`MTU 1100`, 16MB buffers), **Fast** (`MTU 1200`, 25MB buffers, `Nice -5`), and **Super Fast** (`MTU 1232`, 32MB buffers, `Nice -10`), plus live UDP kernel drop counters and RAM cache flush.
- **Auto Reboot System:** Daily, even-interval (`1/2/3/4/6/8/12/24h`), or weekly schedule; Full VPS reboot or Soft Service restart; server timezone switcher; flushes Xray stats safely before rebooting.
- **Security & Cross-OS Hardening:**
  - Encrypted & HMAC-protected release (`AES-256-CBC` + `PBKDF2` + `SHA256` integrity lock).
  - SHA2-256 verified Xray-core download (`.dgst`) & official upstream `dnstt-server` built with SHA256-verified official Go.
  - Least-privilege `xray` and `dnstt` system users (`CAP_NET_BIND_SERVICE` only).
  - Xray routing blocks BitTorrent and private/cloud-metadata IPs (`169.254.0.0/16`, RFC1918, loopback).
  - Auto-frees Ubuntu `systemd-resolved` UDP 53 stub, configures UFW (detecting real SSH ports including Ubuntu `ssh.socket`), Fail2Ban (`ssh.service` + `sshd.service`), and 1GB Swap.
- **Backup & Restore:** Validated `.tar.gz` archives (`chmod 600`) with JSON + `xray -test` pre-checks and automatic rollback.
- **Clean Uninstall / VPS Reset:** Removes all binaries, services, users, configs, cron jobs, sysctl tweaks, login banner, and script firewall rules while keeping SSH access safe.

## Uninstall / Reset VPS

- From interactive dashboard: run `menu` → select **`15` (Uninstall)** and type `UNINSTALL`.
- Standalone one-liner:
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/foridul422/slowdns-v2ray-pro/main/uninstall-slowdns-v2ray.sh)
```
