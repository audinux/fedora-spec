#!/usr/bin/python3

import os
import subprocess

path = "spec"
dir_list = os.listdir(path)

for filename in dir_list:
    with open(os.path.join(path, filename), 'r', encoding='utf-8', errors='replace') as fin:
        lines = fin.readlines()
        for line in lines:
            if line.startswith('Name:'):
                name = line.replace('Name:', '').replace('\n', '').strip() 
                out = subprocess.run(['dnf', 'search', name], capture_output=True)
                if not out.stdout.decode():
                    print(name)
                break
                
