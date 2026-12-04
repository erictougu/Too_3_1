# Ülesanne 28
from random import *

print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

salajane = randint(1, 100)
katsed = 0

if valik == "1":
    # for (maksimaalselt 1000 katset)
    for i in range(1000):
        try:
            pakkumine = int(input("Arva arv (1-100): "))
            katsed += 1
            if pakkumine < salajane:
                print("Liiga väike")
            elif pakkumine > salajane:
                print("Liiga suur")
            else:
                print(f"Õige! Katseid: {katsed}")
                break
        except ValueError:
            print("Viga!")
elif valik == "2":
    # while
    pakkumine = 0
    while pakkumine != salajane:
        try:
            pakkumine = int(input("Arva arv (1-100): "))
            katsed += 1
            if pakkumine < salajane:
                print("Liiga väike")
            elif pakkumine > salajane:
                print("Liiga suur")
        except ValueError:
            print("Viga!")
    print(f"Õige! Katseid: {katsed}")
elif valik == "3":
    # while True
    while True:
        try:
            pakkumine = int(input("Arva arv (1-100): "))
            katsed += 1
            if pakkumine < salajane:
                print("Liiga väike")
            elif pakkumine > salajane:
                print("Liiga suur")
            else:
                print(f"Õige! Katseid: {katsed}")
                break
        except ValueError:
            print("Viga!")
