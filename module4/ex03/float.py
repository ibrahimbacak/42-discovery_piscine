#!/usr/bin/env python3

deger = input("bir sayi gir ")

veri = eval(deger)

if veri == int(veri):
    print("bu integer")
elif type(veri) == int:
    print("bu integer")
else:
    print("bu float")