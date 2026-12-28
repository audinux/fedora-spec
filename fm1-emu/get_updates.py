#!/usr/bin/env python3

import json
import os
import shutil
import sys
import requests


URL_CATALOG="https://thefirmwarehub.com/catalog.json"


def download_file(url, filename):
    response = requests.get(url)

    if response.status_code == 200:
        with open(filename, 'wb') as file:
            file.write(response.content)
        print(f'File downloaded: {filename}')
    else:
        print(f'Failed to download file: {filename}')


download_file(URL_CATALOG, 'catalog.json')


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

if os.path.isfile('versions_new.txt'):
    shutil.copyfile('versions_new.txt', 'versions_old.txt')

with open('versions_new.txt', 'w', encoding="utf-8") as f:
    for item in catalog['firmwares']:
        version = item['version']
        name = item['name']
        f.write(f"{name}-{version}\n")
