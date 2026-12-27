#!/usr/bin/python3

import os
import subprocess
import shutil

path = "spec"
dir_list = os.listdir(path)
nb_dir = len(dir_list)
home = os.getenv("HOME")

for index, filename in enumerate(dir_list):
    print(f"Processing {filename}: {index+1}/{nb_dir}")
    with open(os.path.join(path, filename), 'r', encoding='utf-8', errors='replace') as fin:
        lines = fin.readlines()
        for line in lines:
            if line.startswith('Name:'):
                name = line.replace('Name:', '').replace('\n', '').strip() 
                out = subprocess.run(['dnf', 'search', name], capture_output=True)
                if not out.stdout.decode():
                    specname = f"spec/{name}.spec"
                    print(f" - {specname} copied to SPECS directory")
                    shutil.copy(specname, os.path.join(home, "rpmbuild", "SPECS"))
                break
                
