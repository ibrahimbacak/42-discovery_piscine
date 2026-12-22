#!/usr/bin/env python3
import sys

kelime_sys = len(sys.argv) - 1

if kelime_sys != 2:
    print("none")
else:
    sayac = sys.argv[2].count(sys.argv[1])
    print(sayac)