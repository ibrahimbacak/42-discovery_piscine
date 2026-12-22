#!/usr/bin/env python3
import sys

kelime_sys = len(sys.argv) - 1
if kelime_sys < 1:
    print("none")
else:
    print(f"parameters: {kelime_sys}")

    for i in sys.argv[1:]:
        print(f"{i}: {len(i)}")



