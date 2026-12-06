#!/bin/bash

# Usage: ./fm1-emu-source.sh <TAG>
#        ./fm1-emu-source.sh v0.5.1

git clone https://github.com/joakimeriksson/fm1-emu/
cd fm1-emu
git checkout $1
if [ $? == 1 ]; then
    echo "Wrong branch / tag name: $1"
    exit 1
fi
git submodule update --depth=1 --init --recursive --progress
if [ $? -ne 0 ]; then
    echo "Problem with submodules"
    exit 1
fi
find . -name .git -exec rm -rf {} \;
cd ..
tar cvfz fm1-emu.tar.gz fm1-emu/*
rm -rf fm1-emu
md5sum fm1-emu.tar.gz > fm1-emu-md5sum.txt
