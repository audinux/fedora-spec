#!/usr/bin/python3

from datetime import datetime
import os
import argparse
import locale
import json
import sys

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

    locale.setlocale(locale.LC_TIME, "en_US")

    DATE = datetime.now().strftime('%a %b %d %Y')

    with open("catalog.json", 'r', encoding="utf-8") as f:
        catalog = json.load(f)

    for item in catalog['firmwares']:
        NAME = item['name']
        
        if args.name and not args.name == NAME:
            print(f"Warning: {NAME} skipped")
            continue
        
        URL = item['talk']
        PKG = item['pkg']
        LICENSE = item['lic']
        VERSION = item['version']
        DESCRIPTION = item['what']
        if URL and PKG:
            URL = URL.replace('/issues', '')
            FIRMWARE = 'https://thefirmwarehub.com/' + PKG
            if not PKG.startswith('fw'):
                FIRMWARE = PKG
        else:
            print(f"Warning: PKG or URL null for {NAME}")
            continue

        if not LICENSE or not VERSION or not DESCRIPTION:
            print(f"Warning: LICENSE or VERSION or DESCRIPTION null for {NAME}")
            continue
            
        print(f"Processing {NAME}:")
        print(f" - {VERSION}")
        print(f" - {URL}")
        print(f" - {FIRMWARE}")
        print(f" - {LICENSE}")
        print(f" - {DESCRIPTION}")

        NAME = NAME.replace('/', '_')
        NAME = NAME.replace(' ', '_')
        NAME = NAME.replace('!', '_')
        NAME = NAME.replace('(', '_')
        NAME = NAME.replace(')', '_')
        NAME = NAME.replace('*', '_')
        NAME = NAME.replace('^', '_')
        NAME = NAME.replace('\'', '_')

        with open('fm1-template.spec', 'r') as fin:
            template = fin.readlines()

        spec = []
        for line in template:
            line = line.replace('<NAME>', NAME)
            line = line.replace('<DATE>', DATE)
            line = line.replace('<VERSION>', VERSION)
            line = line.replace('<LICENSE>', LICENSE)
            line = line.replace('<URL>', URL)
            line = line.replace('<FIRMWARE>', FIRMWARE)
            line = line.replace('<DESCRIPTION>', DESCRIPTION)
            line = line.replace('\n', '')
            spec.append(line)

        with open('spec/fm1-' + NAME + '.spec', 'w') as fout:
            fout.write('\n'.join(spec))

    sys.exit(0)
