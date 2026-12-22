#!/usr/bin/env python3
import sys

if len(sys.argv) == 1:
    print("none")
else:
    i = 1
    while i < len(sys.argv):
        if sys.argv[i][-3:].find("ism") == -1:
            print(sys.argv[i] + "ism")
        i+=1

