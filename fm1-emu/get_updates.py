#!/usr/bin/env python3

import json
import os
import shutil
import sys

with open("catalog.json", 'r', encoding="utf-8") as f:
    catalog = json.load(f)


if os.path.isfile('updates_new.txt'):
    shutil.copyfile('updates_new.txt', 'updates_old.txt')

with open('updates_new.txt', 'w', encoding="utf-8") as f:
    for item in catalog['firmwares']:
        url = item['talk']
        pkg = item['pkg']
        if url and pkg:
            url = url.replace('/issues', '')
            download_url = 'https://thefirmwarehub.com/' + pkg + '\n'
            if not pkg.startswith('fw'):
                download_url = pkg + '\n'
            f.write(download_url)
