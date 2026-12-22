#!/usr/bin/env python3
import sys
 
kelime_sayisi = len(sys.argv) - 1
if kelime_sayisi > 1:
    while kelime_sayisi > 0:
        print(sys.argv[kelime_sayisi])
        kelime_sayisi -= 1
else:
    print("NONE")