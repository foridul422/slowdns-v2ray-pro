#!/usr/bin/env bash
# ==============================================================================
# SlowDNS + V2Ray Pro — Clean Uninstaller
# Protected Release — Script by Foridul
# ==============================================================================
set -euo pipefail
[[ ${EUID:-$(id -u)} -eq 0 ]] || { echo "Please run as root (sudo bash $0)." >&2; exit 1; }
if ! command -v openssl >/dev/null 2>&1; then
    apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq openssl >/dev/null
fi
_K="axBRZxce1wp1aOCxsuWxJxJv0z1jM+j8"
_PAYLOAD="$(cat << 'FORIDUL_ENC_EOF'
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
8CmQyS5QMriz4DZpdT03vQ==
FORIDUL_ENC_EOF
)"
_DEC="$(printf '%s\n' "$_PAYLOAD" | openssl enc -d -aes-256-cbc -pbkdf2 -iter 50000 -a -pass "pass:$_K")" || {
    echo "Integrity/decryption error." >&2; exit 1;
}
eval "$_DEC"