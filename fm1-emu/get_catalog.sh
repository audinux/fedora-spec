#!/bin/bash

set -euo pipefail

URL="https://thefirmwarehub.com/catalog.json"

curl -fsSL \
    -A "Audinux-Firmware-Packager/1.0 (Fedora)" \
    "$URL" \
    -o catalog.json

jq 'keys' catalog.json

