#!/usr/bin/env python3

sayi = 0
while sayi <= 10:
    print(f"Table of {sayi}: " , end="")
    i = 0
    while i <= 10:
        print(f"{i*sayi} " , end = "")
        i+=1
    print()
    sayi+=1

