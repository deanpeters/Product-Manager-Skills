#!/usr/bin/env bash
# Render a readout (Markdown) to PDF: page 1 is the one-pager, the rest is detail.
# Needs pandoc and weasyprint. Usage: render_readout.sh <readout.md> [out.pdf]
set -euo pipefail
in="$1"; out="${2:-${in%.md}.pdf}"
if [[ -e "$out" || -L "$out" ]]; then
  echo "Preserving existing readout: $out. Choose a new output filename." >&2
  exit 1
fi
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
pandoc "$in" -s --metadata title="Readout" -c "$here/readout.css" -o "$tmp/r.html"
python3 - "$tmp/r.html" <<'PY'
import re, sys
p = sys.argv[1]; s = open(p).read()
open(p, "w").write(re.sub(r'<header id="title-block-header">.*?</header>', '', s, flags=re.S))
PY
weasyprint "$tmp/r.html" "$tmp/readout.pdf"
# Exclusive creation also prevents a concurrent writer from being overwritten.
python3 - "$tmp/readout.pdf" "$out" <<'PY'
import shutil, sys
with open(sys.argv[1], 'rb') as source, open(sys.argv[2], 'xb') as target:
    shutil.copyfileobj(source, target)
PY
echo "$out"
