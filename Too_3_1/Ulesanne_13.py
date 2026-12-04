# Ülesanne 13
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

kogus = 0
summa = 0

if valik == "1":
    # for
    for i in range(100, 1001):
        if i % 7 == 0:
            print(i, end=" ")
            kogus += 1
            summa += i
elif valik == "2":
    # while
    i = 100
    while i <= 1000:
        if i % 7 == 0:
            print(i, end=" ")
            kogus += 1
            summa += i
        i += 1
elif valik == "3":
    # while True
    i = 100
    while True:
        if i % 7 == 0:
            print(i, end=" ")
            kogus += 1
            summa += i
        i += 1
        if i > 1000:
            break

print()
print(f"Kogus: {kogus}, summa: {summa}")
