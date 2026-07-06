#!/usr/bin/env bash
#
# download.sh — fetch the large offline archives listed in sources.tsv
#
# The heavy archives (Wikipedia ZIM, Gutenberg, etc.) are NOT stored in this
# git repo — they are gigabytes to terabytes. This script fetches them onto a
# destination drive and records checksums so they can be verified for years.
#
# URLs in sources.tsv are pointers/placeholders; catalogs change. Review and
# update sources.tsv to the exact current download links before a real run.
#
# Usage:
#   bash download.sh --dry-run           # show what would be fetched, fetch nothing
#   bash download.sh                     # download to ./downloads
#   DEST=/mnt/archive bash download.sh   # download to a chosen destination
#
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCES="${SOURCES:-$HERE/sources.tsv}"
DEST="${DEST:-$HERE/downloads}"
CHECKSUMS="$HERE/checksums.sha256"
DRY_RUN=0

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    -h|--help) grep '^#' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown argument: $arg" >&2; exit 2 ;;
  esac
done

if [[ ! -f "$SOURCES" ]]; then
  echo "ERROR: sources file not found: $SOURCES" >&2
  exit 1
fi

# Pick a downloader
if command -v wget >/dev/null 2>&1; then
  DL() { wget -c -O "$1" "$2"; }
elif command -v curl >/dev/null 2>&1; then
  DL() { curl -fL -C - -o "$1" "$2"; }
else
  echo "ERROR: need wget or curl installed." >&2
  exit 1
fi

echo "Sources : $SOURCES"
echo "Dest    : $DEST"
echo "Dry run : $([[ $DRY_RUN -eq 1 ]] && echo yes || echo no)"
echo

[[ $DRY_RUN -eq 0 ]] && mkdir -p "$DEST"

count=0
while IFS=$'\t' read -r category name url; do
  # skip comments and blank lines
  [[ -z "${category:-}" || "${category:0:1}" == "#" ]] && continue
  [[ -z "${url:-}" ]] && continue
  count=$((count+1))
  out="$DEST/${category}__${name}"
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '  [%s] %-28s -> %s\n' "$category" "$name" "$url"
    continue
  fi
  echo ">> [$category] $name"
  echo "   $url -> $out"
  if DL "$out" "$url"; then
    echo "   ok"
  else
    echo "   WARNING: download failed for $name (check/refresh the URL in sources.tsv)" >&2
  fi
done < "$SOURCES"

echo
if [[ $DRY_RUN -eq 1 ]]; then
  echo "Dry run complete: $count archive(s) would be fetched."
  echo "Edit sources.tsv with current URLs, then run without --dry-run."
  exit 0
fi

echo "Downloaded $count archive(s) to $DEST."
echo "Generating checksums -> $CHECKSUMS"
( cd "$DEST" && find . -type f ! -name '*.part' -print0 | sort -z \
    | xargs -0 sha256sum ) > "$CHECKSUMS" 2>/dev/null || true
echo "Done. Verify anytime with: bash verify.sh"
