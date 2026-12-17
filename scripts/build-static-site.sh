#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT_DIR="${1:-$ROOT_DIR/dist}"

# Refuse destructive output locations.
if [[ "$OUTPUT_DIR" == "$ROOT_DIR" || "$OUTPUT_DIR" == "$ROOT_DIR/" ]]; then
  echo "Refusing to use the repository root as the output directory." >&2
  exit 1
fi

rm -rf -- "$OUTPUT_DIR"
mkdir -p -- "$OUTPUT_DIR"

# Copy only public website files. Never publish hosting or repository config.
shopt -s nullglob
for file in "$ROOT_DIR"/*.html "$ROOT_DIR"/*.css "$ROOT_DIR"/*.js \
            "$ROOT_DIR"/*.json "$ROOT_DIR"/*.txt \
            "$ROOT_DIR"/*.xml "$ROOT_DIR"/*.webmanifest "$ROOT_DIR"/*.ico \
            "$ROOT_DIR"/*.png "$ROOT_DIR"/*.jpg "$ROOT_DIR"/*.jpeg \
            "$ROOT_DIR"/*.webp "$ROOT_DIR"/*.avif; do
  [[ -f "$file" ]] || continue
  [[ "$(basename -- "$file")" == "vercel.json" ]] && continue
  cp -p -- "$file" "$OUTPUT_DIR/"
done

# These directories contain the website's runtime media, data and scripts.
for directory in assets data js; do
  if [[ -d "$ROOT_DIR/$directory" ]]; then
    cp -a -- "$ROOT_DIR/$directory" "$OUTPUT_DIR/"
  fi
done

# Cloudflare Workers Static Assets applies this metadata at the edge.
cp -p -- "$ROOT_DIR/_headers" "$OUTPUT_DIR/_headers"

# Enforce the site-wide raster-only image policy before publishing.
if find "$OUTPUT_DIR" -type f -iname '*.svg' -print -quit | grep -q .; then
  echo "SVG assets are not permitted in the production output." >&2
  exit 1
fi
if grep -RniE '\.svg([?#" ]|$)|<svg[[:space:]>]|image/svg\+xml' \
    --include='*.html' --include='*.css' --include='*.js' --include='*.json' --include='*.webmanifest' "$OUTPUT_DIR"; then
  echo "SVG references or inline SVG markup remain in production source." >&2
  exit 1
fi

# Fail the build instead of deploying an incomplete site.
for required in index.html 404.html offline.html site.css site.js service-worker.js manifest.webmanifest robots.txt sitemap.xml llms.txt _headers; do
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

# Check every local /assets/... reference in the actual deployable output.
node "$ROOT_DIR/scripts/check-static-assets.mjs" "$OUTPUT_DIR"

if [[ -e "$OUTPUT_DIR/vercel.json" || -e "$OUTPUT_DIR/wrangler.jsonc" ]]; then
  echo "Deployment configuration leaked into the public output." >&2
  exit 1
fi

printf 'AARAMORA static site prepared at %s\n' "$OUTPUT_DIR"
printf 'Published files: '
find "$OUTPUT_DIR" -type f | wc -l
