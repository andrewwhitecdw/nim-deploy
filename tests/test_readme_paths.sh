#!/usr/bin/env bash
set -e
README="cloud-service-providers/azure/promptflow/README.md"
if ! grep -q 'data/product_info/create-nv-embedd-search.ipynb' "$README"; then
  echo "ERROR: README step 4 does not reference the expected notebook path" >&2
  exit 1
fi
if ! grep -q 'cp .*data/product_info/create-nv-embedd-search.ipynb' "$README"; then
  echo "ERROR: README copy command does not place notebook in data/product_info/" >&2
  exit 1
