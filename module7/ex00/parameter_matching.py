#!/usr/bin/env python3
import sys

kelime_sys = len(sys.argv) - 1

if kelime_sys == 1:
    kullanci_inputu = input("What was the parameter? ")
    paramewtre = sys.argv[1]
    if kullanci_inputu == paramewtre:
        print("Good job!")
    else:
        print("Nope , sorry...")
else:
    print("none")