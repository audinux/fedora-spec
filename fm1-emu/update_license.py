#!/usr/bin/python3

import os
import shutil
import argparse
import locale
import json
import re
import requests
import sys

from datetime import datetime
from unidecode import unidecode

# <NAME>
# <VERSION>
# <LICENSE>
# <URL>
# <FIRMWARE>
# <DESCRIPTION>

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", help="Firmware name", type=str, default="")
    args = parser.parse_args()

    with open("catalog.json", 'r', encoding="utf-8") as f:
        catalog = json.load(f)

    for item in catalog['firmwares']:
        NAME = item['name']
        ID = item['id']
        if args.name and not args.name == ID:
            #print(f"Warning: {NAME} skipped")
            continue

        LICENSE = item['lic']

        print(f"Processing {NAME} ...")

        filename = 'spec/fm1-' + NAME + '.spec'

        if not os.path.isfile(filename):
            print(f"Warning: {filename} not found")
            continue
        
        with open(filename) as fin:
            template = fin.readlines()

        spec = []
        for line in template:
            line = line.replace('\n', '')
            if 'License:' in line:
                license_line = f"License: {LICENSE}"
                if license_line==line:
                    print(f"Warning: same license")
                line = f"License: {LICENSE}"
            spec.append(line)

        with open(filename, 'w') as fout:
            fout.write('\n'.join(spec))
        home = os.getenv("HOME")
        shutil.copy(filename, os.path.join(home, "rpmbuild", "SPECS"))

    sys.exit(0)
