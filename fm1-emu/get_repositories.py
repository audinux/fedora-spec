#!/usr/bin/env python3

import json
import csv
import requests
import sys

with open("catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)

for item in catalog['firmwares']:
    url = item['talk']
    pkg = item['pkg']
    if url and pkg:
        url = url.replace('/issues', '')
        download_url = 'https://thefirmwarehub.com/' + pkg
        print(download_url)

        response = requests.get(download_url)

        if response.status_code == 200:
            with open(pkg, 'wb') as file:
                file.write(response.content)
                print('File downloaded successfully')
        else:
            print('Failed to download file')
