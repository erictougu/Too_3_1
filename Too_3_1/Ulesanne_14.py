# Ülesanne 14
from random import *

print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

N = randint(1, 20)
print(f"N = {N}")
korrutis = 1

if valik == "1":
    # for
    for i in range(1, N + 1):
        korrutis *= i
elif valik == "2":
    # while
    i = 1
    while i <= N:
        korrutis *= i
        i += 1
elif valik == "3":
    # while True
    i = 1
    while True:
        korrutis *= i
        i += 1
        if i > N:
            break

print(f"Korrutis: {korrutis}")
