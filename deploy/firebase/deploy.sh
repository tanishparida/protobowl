#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/../.." && pwd)"
rm -rf public
mkdir -p public
cp -R "$repo_root/build/release/." public/
firebase deploy --only hosting --project dd-trainer-1v1
