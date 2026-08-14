#!/bin/bash
set -euo pipefail

README="cloud-service-providers/azure/workshops/rag-aks/README.md"

if grep -q -- '--skip-gpu-driver-install' "$README"; then
  echo "ERROR: README still uses deprecated --skip-gpu-driver-install flag" >&2
  exit 1
fi

if ! grep -q -- '--gpu-driver none' "$README"; then
  echo "ERROR: README does not use --gpu-driver none" >&2
  exit 1
fi
