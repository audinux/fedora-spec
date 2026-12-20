# FM1

## Building a firmware

First, download the SDK:
```bash
$ git clone --depth 1 --branch AC79NN_SDK_V1.2.1_2023-12-13 https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK.git ~/fw-AC79_AIoT_SDK
```

Then, using this script, download the toolchain:
```bash
#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Leo Kuroshita (@kurogedelic), Hügelton Instruments
# Download JieLi's Linux toolchain (clang 4.0.1 for pi32v2) and link it as DEST/toolchain.
#   tools/get_toolchain.sh [DEST]      (default: ~/.jieli)
set -e
DEST="${1:-$HOME/.jieli}"
mkdir -p "$DEST"
curl -fL --retry 3 https://pkgman.jieliapp.com/s/linux-toolchain | tar -xJ -C "$DEST"
TC="$(ls -d "$DEST"/jieli-linux-toolchains-* | sort | tail -1)"
ln -sfn "$(basename "$TC")" "$DEST/toolchain"
echo "JIELI_TOOLCHAIN=$DEST/toolchain ($(basename "$TC"))"
```

Then, build the firmware:
```
$ ./build.sh
```

## Getting the list of firmware from thefirmwarehub

To get the catalog:
```bash
$ ./get_catalog.sh
```

Then, get the updates:
```
$ ./get_updates.sh
$ diff updates_new.txt updates_old.txt
```

Adjust the diff and put this content into updates.sh.
Download the firmwares and generate the updated specs int ~/rpmbuild/SPECS:
```
$ ./updates.sh
```

From time to time, do a complete generation and check if some firmwares are missing in the Audinux repository:
```
$ ./generate_spec.py
$ ./check_build.py
```
