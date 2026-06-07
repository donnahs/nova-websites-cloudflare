#!/usr/bin/env bash
set -euo pipefail

SITE="${1:-}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ -z "$SITE" ]]; then
  echo "Usage: $0 <site-folder-name>"
  echo "Example: $0 customer-support-agent"
  exit 2
fi

DIR="$ROOT/sites/$SITE"
if [[ ! -f "$DIR/index.html" ]]; then
  echo "Missing site or index.html: $DIR"
  exit 1
fi

PROJECT="matt-$SITE"

echo "Deploying $DIR to Cloudflare Pages project: $PROJECT"
npx wrangler pages deploy "$DIR" --project-name "$PROJECT" --branch main
