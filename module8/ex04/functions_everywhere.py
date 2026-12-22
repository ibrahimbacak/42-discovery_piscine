#!/usr/bin/env python3
import sys

def shrink(metin):
    print(metin[:8])

def enlarge(metin):
    print(metin + "Z" * (8 - len(metin)))

if len(sys.argv) < 2:
    print("none")
elif sys.argv == int:
    print("none")
else:
    sira = 1
    while sira < len(sys.argv):
        kelime = sys.argv[sira]
        if len(kelime) > 8:
            shrink(kelime)
        elif len(kelime) < 8:
            enlarge(kelime)
        else:
            print(kelime)
        sira = sira + 1
