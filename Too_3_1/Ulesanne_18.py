# Ülesanne 18
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for i in range(20, 51):
        if i % 3 == 0 and i % 5 != 0:
            print(i, end=" ")
elif valik == "2":
    # while
    i = 20
    while i <= 50:
        if i % 3 == 0 and i % 5 != 0:
            print(i, end=" ")
        i += 1
elif valik == "3":
    # while True
    i = 20
    while True:
        if i % 3 == 0 and i % 5 != 0:
            print(i, end=" ")
        i += 1
        if i > 50:
            break
print()
