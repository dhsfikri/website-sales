#!/bin/bash
# Pasang RTK (Rust Token Killer) untuk jimat token. Cloud sahaja.
set -uo pipefail

[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0

RTK_VERSION="v0.49.0"
export PATH="$HOME/.local/bin:$PATH"
here="$(cd "$(dirname "$0")" && pwd)"

# Pasang binary kalau belum ada. Gagal pun jangan halang session.
if ! command -v rtk >/dev/null 2>&1; then
  RTK_VERSION="$RTK_VERSION" sh "$here/rtk-install.sh" >/dev/null 2>&1 \
    || { echo "[rtk] pemasangan gagal, session diteruskan tanpa RTK" >&2; exit 0; }
fi

# Daftar hook Claude Code kalau belum didaftar (idempotent)
if ! grep -q "rtk hook claude" "$HOME/.claude/settings.json" 2>/dev/null; then
  rtk init -g --auto-patch >/dev/null 2>&1 \
    || echo "[rtk] rtk init gagal" >&2
fi

# Pastikan rtk ada dalam PATH untuk session
[ -n "${CLAUDE_ENV_FILE:-}" ] && echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$CLAUDE_ENV_FILE"
exit 0
