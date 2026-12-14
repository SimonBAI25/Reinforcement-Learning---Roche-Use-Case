#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python lager.py 1
python lager.py 2
