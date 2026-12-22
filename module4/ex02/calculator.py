#!/usr/bin/env python3

sayi1 = int(input("birinci sayiyi gir "))
sayi2 = int(input("ikinci sayiyi gir "))

if sayi1 & sayi2 == 0 | sayi2 == 0:
    print("payda veya pay ve payda 0 olamaz ")
else:
    print(f"{sayi1} / {sayi2} = {sayi1/sayi2}")
print(f"{sayi1} + {sayi2} = {sayi1+sayi2}")
print(f"{sayi1} - {sayi2} = {sayi1-sayi2}")
print(f"{sayi1} * {sayi2} = {sayi1*sayi2}")