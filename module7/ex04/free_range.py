#!/usr/bin/env python3
import sys

if  len(sys.argv) == 3:
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    if a > b:
        print("a degeri b den buyuk olamaz")
    else:
        dizi = list(range(a, b + 1))
        print(dizi)
else:
    print("none")
