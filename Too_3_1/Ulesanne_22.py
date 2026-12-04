# Ülesanne 22
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

summa = 0

if valik == "1":
    # for
    for i in range(100, 201):
        if i % 17 == 0:
            summa += i
elif valik == "2":
    # while
    i = 100
    while i <= 200:
        if i % 17 == 0:
            summa += i
        i += 1
elif valik == "3":
    # while True
    i = 100
    while True:
        if i % 17 == 0:
            summa += i
        i += 1
        if i > 200:
            break

print(f"Summa: {summa}")
