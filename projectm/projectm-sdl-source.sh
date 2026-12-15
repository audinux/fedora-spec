#!/bin/bash

# Usage: ./projectm-sdl-source.sh <tag>
#        ./projectm-sdl-source.sh master

git clone https://github.com/projectM-visualizer/frontend-sdl-cpp
cd frontend-sdl-cpp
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
tar cvfz frontend-sdl-cpp.tar.gz frontend-sdl-cpp/*
rm -rf frontend-sdl-cpp
md5sum frontend-sdl-cpp.tar.gz > frontend-sdl-cpp-md5sum.txt
