#!/usr/bin/env bash
#
# download.sh — fetch the large offline archives listed in sources.tsv
#
# The heavy archives (Wikipedia ZIM, Gutenberg, etc.) are NOT stored in this
# git repo — they are gigabytes to terabytes. This script fetches them onto a
# destination drive and records checksums so they can be verified for years.
#
# Catalog URLs are pointers. Only rows marked direct are downloaded. Before a
# real run, replace a catalog row with an exact file URL and record its hash.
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
downloaded=0
skipped=0
while IFS=$'\t' read -r category name url kind format license expected_sha; do
  # skip comments and blank lines
  [[ -z "${category:-}" || "${category:0:1}" == "#" ]] && continue
  [[ -z "${url:-}" ]] && continue
  count=$((count+1))
  if [[ "${kind:-catalog}" != "direct" ]]; then
    echo "-- [$category] $name: catalog entry only; pin an exact file URL before downloading"
    skipped=$((skipped+1))
    continue
  fi
  out="$DEST/${category}__${name}"
  if [[ $DRY_RUN -eq 1 ]]; then
    printf '  [%s] %-28s -> %s\n' "$category" "$name" "$url"
    continue
  fi
  echo ">> [$category] $name"
  echo "   $url -> $out"
  part="$out.part"
  if DL "$part" "$url"; then
    if [[ -n "${expected_sha:-}" && "${expected_sha}" != "-" ]]; then
      actual_sha="$(sha256sum "$part" | awk '{print $1}')"
      if [[ "$actual_sha" != "$expected_sha" ]]; then
        echo "   ERROR: expected SHA-256 $expected_sha but got $actual_sha" >&2
        rm -f "$part"
        exit 1
      fi
    fi
    mv -f "$part" "$out"
    downloaded=$((downloaded+1))
    echo "   verified and installed"
  else
    echo "   WARNING: download failed for $name (check/refresh the URL in sources.tsv)" >&2
    rm -f "$part"
  fi
done < "$SOURCES"

echo
if [[ $DRY_RUN -eq 1 ]]; then
  echo "Dry run complete: $count archive(s) would be fetched."
  echo "Edit sources.tsv with current URLs, then run without --dry-run."
  exit 0
fi

echo "Processed $count source row(s): downloaded $downloaded, skipped $skipped."
echo "Generating checksums -> $CHECKSUMS"
( cd "$DEST" && find . -type f ! -name '*.part' -print0 | sort -z \
    | xargs -0 sha256sum ) > "$CHECKSUMS"
echo "Done. Verify anytime with: bash verify.sh"
