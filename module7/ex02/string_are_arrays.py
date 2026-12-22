#!/usr/bin/env python3
import sys

kelime_sys = len(sys.argv) - 1

if kelime_sys == 1:
    paramewtre = sys.argv[1]
    z_sayisi = paramewtre.count("z")
    if z_sayisi > 0:
        print(z_sayisi * "z")
    else:
        print("none")
else:
    print("none")