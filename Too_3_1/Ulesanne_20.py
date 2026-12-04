# Ülesanne 20
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

summa = 0

if valik == "1":
    # for
    for i in range(1, 51):
        if i % 5 == 0 or i % 7 == 0:
            summa += i
elif valik == "2":
    # while
    i = 1
    while i <= 50:
        if i % 5 == 0 or i % 7 == 0:
            summa += i
        i += 1
elif valik == "3":
    # while True
    i = 1
    while True:
        if i % 5 == 0 or i % 7 == 0:
            summa += i
        i += 1
        if i > 50:
            break

print(f"Summa: {summa}")
