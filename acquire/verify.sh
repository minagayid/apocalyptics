#!/usr/bin/env bash
#
# verify.sh — check the integrity of downloaded archives against stored checksums.
#
# Run this on a schedule (see docs/maintenance.md). It catches silent bit-rot
# before it spreads. If a file fails, restore it from a known-good copy in
# another cache before doing anything else.
#
# Usage:
#   bash verify.sh                       # verify ./downloads against checksums.sha256
#   DEST=/mnt/archive bash verify.sh     # verify a chosen location
#
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${DEST:-$HERE/downloads}"
CHECKSUMS="${CHECKSUMS:-$HERE/checksums.sha256}"

if [[ ! -f "$CHECKSUMS" ]]; then
  echo "ERROR: no checksum file at $CHECKSUMS" >&2
  echo "Run download.sh first, or generate one with:" >&2
  echo "  ( cd \"$DEST\" && find . -type f -print0 | sort -z | xargs -0 sha256sum ) > \"$CHECKSUMS\"" >&2
  exit 1
fi

if [[ ! -d "$DEST" ]]; then
  echo "ERROR: destination not found: $DEST" >&2
  exit 1
fi

echo "Verifying files in $DEST against $CHECKSUMS ..."
echo

if ( cd "$DEST" && sha256sum -c "$CHECKSUMS" --strict ); then
  echo
  echo "OK: all files verified. Archive integrity confirmed ($(date +%Y-%m-%d))."
  exit 0
else
  echo
  echo "FAILURE: one or more files did not verify." >&2
  echo "Restore the failed file(s) from a known-good cache, then re-run." >&2
  echo "See docs/maintenance.md and checklists/distributed-caches.md." >&2
  exit 1
fi
