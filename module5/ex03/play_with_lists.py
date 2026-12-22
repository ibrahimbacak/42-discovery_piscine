#!/usr/bin/env python3

dizi = [1,2,3,-2,4,33,443,-21,2,2,2]
dizi2 = []

i = 0
while i < len(dizi):
    dizi2.append(dizi[i] + 2)
    i += 1

print(dizi)
print(set(dizi2))

