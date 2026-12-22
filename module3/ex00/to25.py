#!/usr/bin/env python3

sayi = int(input("Enter a number less than 25 "))

if sayi > 25:
    print("ERROR")
elif sayi <= 25:
    while sayi <= 25:
        print(f"nside the loop, my variable is {sayi}")
        sayi+=1