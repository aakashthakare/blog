#!/usr/bin/env bash
set -euo pipefail

slug="${1:-}"
if [ -z "$slug" ]; then
  read -r -p "Post slug (e.g. aws-cost-tips): " slug
fi

# Normalize to a safe kebab-case slug
slug="$(printf '%s' "$slug" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//')"
if [ -z "$slug" ]; then
  echo "Invalid slug." >&2
  exit 1
fi

dir="blogposts/$slug"
file="$dir/$slug.md"

if [ -e "$dir" ]; then
  echo "Post already exists: $dir" >&2
  exit 1
fi

default_title="$(printf '%s' "$slug" | tr '-' ' ' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2)}1')"
read -r -p "Title [$default_title]: " title
title="${title:-$default_title}"

read -r -p "Labels (comma-separated, optional): " labels
read -r -p "Start as draft? [Y/n]: " draft_ans
case "${draft_ans:-Y}" in
  [Nn]*) draft="true" ;;
  *) draft="true" ;;
esac
# Fix: 'n' should publish immediately if explicitly chosen
case "${draft_ans:-Y}" in
  [Nn]*) draft="false" ;;
  *) draft="true" ;;
esac

mkdir -p "$dir/images"

cat > "$file" <<EOF
---
layout: post
permalink: /
title: "$title"
labels: $labels
draft: $draft
---

EOF

echo "Created $file"