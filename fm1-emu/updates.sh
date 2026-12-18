#!/bin/bash

URLS="https://thefirmwarehub.com/fw/loom-0.39.fwsc
https://thefirmwarehub.com/fw/quantumgammawave-3.4.54.fwsc
https://thefirmwarehub.com/fw/fiendbox-1.0.fwsc
https://thefirmwarehub.com/fw/dwgs8000-1.2.0.fwsc
https://thefirmwarehub.com/fw/sizhu-0050.fwsc
https://thefirmwarehub.com/fw/muckefm-0.7.0.fwsc
https://thefirmwarehub.com/fw/phreak-0.9.210.fwsc
https://thefirmwarehub.com/fw/fmarcave-0.33.3.fwsc
https://thefirmwarehub.com/fw/aether-1.0.0.fwsc
https://thefirmwarehub.com/fw/rave93-1.2.0.fwsc
https://thefirmwarehub.com/fw/fmtron-1.9.53.fwsc
https://thefirmwarehub.com/fw/batuquebr-0.1.fwsc"

for Files in $URLS
do
    wget $Files
done

FIRMWARES="loom
quantumgammawave
fiendbox
dwgs8000
sizhu
muckefm
phreak
fmarcave
aether
rave93
fmtron
batuquebr"

for Files in $FIRMWARES
do
    ./generate_spec.py --name $Files
done
