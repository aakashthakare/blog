#!/usr/bin/env bash
set -euo pipefail

slug="${1:-}"
if [ -z "$slug" ]; then
  echo "Usage: $0 <post-slug>" >&2
  exit 1
fi

dir="blogposts/$slug"
file="$dir/$slug.md"

if [ -e "$dir" ]; then
  echo "Post already exists: $dir" >&2
  exit 1
fi

mkdir -p "$dir/images"

cat > "$file" <<EOF
---
title: "$slug"
draft: true
---

EOF

echo "Created $file"