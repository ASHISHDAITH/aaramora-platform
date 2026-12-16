#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT_DIR="${1:-"$ROOT_DIR/dist"}"

# Refuse destructive output locations.
if [[ "$OUTPUT_DIR" == "$ROOT_DIR" || "$OUTPUT_DIR" == "$ROOT_DIR/" ]]; then
  echo "Refusing to use the repository root as the output directory." >&2
  exit 1
fi

rm -rf -- "$OUTPUT_DIR"
mkdir -p -- "$OUTPUT_DIR"

# Copy only public website files from the repository root.
find "$ROOT_DIR" -maxdepth 1 -type f \\
  \\( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.json' \\
     -o -name '*.svg' -o -name '*.txt' -o -name '*.xml' -o -name '*.webmanifest' \\
     -o -name '*.ico' -o -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' \\
     -o -name '*.webp' -o -name '*.avif' \\
  \\) -exec cp -p -- {} "$OUTPUT_DIR/" \\;

# These directories contain the website's runtime media, data and scripts.
for directory in assets data js; do
  if [[ -d "$ROOT_DIR/$directory" ]]; then
    cp -a -- "$ROOT_DIR/$directory" "$OUTPUT_DIR/"
  fi
done

# Cloudflare Pages reads this file from the published asset directory.
if [[ -f "$ROOT_DIR/_headers" ]]; then
  cp -p -- "$ROOT_DIR/_headers" "$OUTPUT_DIR/_headers"
fi

# Fail the build instead of deploying an incomplete site.
for required in index.html 404.html offline.html site.css site.js service-worker.js manifest.webmanifest robots.txt sitemap.xml _headers; do
  if [[ ! -s "$OUTPUT_DIR/$required" ]]; then
    echo "Required website file missing from output: $required" >&2
    exit 1
  fi
done

for directory in assets data js; do
  if [[ ! -d "$OUTPUT_DIR/$directory" ]]; then
    echo "Required website directory missing from output: $directory" >&2
    exit 1
  fi
done

printf 'AARAMORA static site prepared at %s\\n' "$OUTPUT_DIR"
printf 'Published files: '
find "$OUTPUT_DIR" -type f | wc -l
