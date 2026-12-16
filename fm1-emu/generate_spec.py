#!/usr/bin/python3

from datetime import datetime
import os
import shutil
import argparse
import locale
import json
import re
import sys

# <NAME>
# <VERSION>
# <LICENSE>
# <URL>
# <FIRMWARE>
# <DESCRIPTION>

def normalize_rpm_version(version):
    match = re.match(r'^(\d+(?:\.\d+)*)(?:-(.*))?$', version)

    if not match:
        print(f"Error: Invalid version: {version}")
        return None, None
    
    base_version = match.group(1)
    suffix = match.group(2)

    if suffix:
        release = "1." + re.sub(r'[^a-zA-Z0-9._+]', '.', suffix)
    else:
        release = "1"

    return base_version, release


# Check if the spec exists and is set for this version
def check_version(name, version, release):
    filename = 'spec/fm1-' + NAME + '.spec'
    version_check = False
    release_check = False
    if os.path.isfile(filename):
        with open('spec/fm1-' + NAME + '.spec', 'r') as fin:
            lines = fin.readlines()
            for line in lines:
                line = line.replace('\n', '')
                if line == f"Version: {version}":
                    version_check = True
                if line == f"Release: {release}%{{?dist}}":
                    release_check = True
                if release_check and version_check:
                    return True
    return False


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

        VERSION, RELEASE = normalize_rpm_version(VERSION)
        if not VERSION:
            print(f"Warning: problem with version {VERSION} for {NAME}")
            continue
        
        print(f"Processing {NAME} ...")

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
            line = line.replace('<RELEASE>', RELEASE)
            line = line.replace('\n', '')
            spec.append(line)

        filename = 'spec/fm1-' + NAME + '.spec'
        if not filename.isascii():
            print(f"Error: {NAME} is not ascii. Skipping.")
            continue

        if check_version(NAME, VERSION, RELEASE):
            print(f"Warning: spec {NAME} is already at {VERSION}")
        else:
            with open(filename, 'w') as fout:
                fout.write('\n'.join(spec))
            home = os.getenv("HOME")
            shutil.copy(filename, os.path.join(home, "rpmbuild", "SPECS"))
            
    sys.exit(0)
