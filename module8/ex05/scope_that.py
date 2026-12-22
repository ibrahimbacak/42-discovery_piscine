#!/usr/bin/env python3

def add_one(number):
    number += 1
    return number


if True:
    degisken = 10
    print(f"Fonksiyon çağrilmadan önce: {degisken}")
    # add_one(degisken)
    # print(f"Fonksiyon çağrildiktan sonra: {degisken}")
print(add_one(10))
