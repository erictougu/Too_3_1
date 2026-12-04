# Ülesanne 11
from random import *

print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

jagaja = randint(1, 99)
print(f"Juhuslik arv: {jagaja}")
korrutis = 1
leiti = False

if valik == "1":
    # for
    for i in range(11, 100, 2):
        if i % jagaja == 0:
            korrutis *= i
            leiti = True
elif valik == "2":
    # while
    i = 11
    while i < 100:
        if i % jagaja == 0:
            korrutis *= i
            leiti = True
        i += 2
elif valik == "3":
    # while True
    i = 11
    while True:
        if i % jagaja == 0:
            korrutis *= i
            leiti = True
        i += 2
        if i >= 100:
            break

if leiti:
    print(f"Korrutis: {korrutis}")
else:
    print("Sobivaid arve ei leitud.")
