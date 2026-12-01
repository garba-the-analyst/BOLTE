#!/usr/bin/env bash
# Package the GitHub Pages bundle from website/. The site is self-contained
# (fonts, logos and styles all live under website/assets), so this only copies
# the folder and strips internal documentation. The public all-member
# questionnaire is bundled too, with the logo asset it references.
# Usage: ./build-scripts/package-pages.sh [out-dir]   (default: <root>/_pages)
# Preview: python3 -m http.server -d _pages 8080
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/_pages}"
rm -rf "$OUT"
mkdir -p "$OUT"
cp -r "$ROOT/website/." "$OUT/"
rm -f "$OUT/FUNCTIONAL-SPEC.md" "$OUT/README.md"
touch "$OUT/.nojekyll"
# Public questionnaire only (the Stage 1/2 onboarding forms stay private).
# Source links point at ../forms/ for local preview; rewrite them for the bundle.
mkdir -p "$OUT/forms" "$OUT/assets/logo-placeholder"
cp "$ROOT/forms/all-member-questionnaire.html" "$OUT/forms/"
cp "$ROOT/assets/logo-placeholder/bolte-lockup-dark.png" "$OUT/assets/logo-placeholder/"
grep -rl '\.\./forms/' "$OUT" --include='*.html' | xargs -r sed -i 's|\.\./forms/|forms/|g'
echo "Pages bundle ready: $OUT"
du -sh "$OUT"
