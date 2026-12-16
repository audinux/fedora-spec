#!/bin/bash

firmware="$1"

fm1-emu --fwsc "$firmware" --ms 50 --wav /tmp/fm1-test.wav > /tmp/fm1-log.txt 2>&1

if [ $? -eq 0 ]; then
    echo "Firmware $firmware: execution OK"
else
    echo "Firmware $firmware: execution FAILED"
    exit 1
fi

