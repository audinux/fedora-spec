#!/bin/bash

URLS="https://thefirmwarehub.com/fw/felucca-1.8.5.fwsc
https://thefirmwarehub.com/fw/niagara-0.4.2.fwsc
https://thefirmwarehub.com/fw/matryoshka-1.41.2.fwsc
https://thefirmwarehub.com/fw/manifold-1.1.0.fwsc
https://thefirmwarehub.com/fw/quantumgammawave-3.4.1.fwsc
https://thefirmwarehub.com/fw/abyss-1.3.fwsc
https://thefirmwarehub.com/fw/openvalive-0.3.1.fwsc
https://thefirmwarehub.com/fw/fm1dark-0.16.0.fwsc
https://thefirmwarehub.com/fw/anemoa-2.3.1.fwsc
https://thefirmwarehub.com/fw/bloom-0.4.fwsc
https://thefirmwarehub.com/fw/estela-1.1.0.fwsc"

for Files in $URLS
do
    wget $Files
done

