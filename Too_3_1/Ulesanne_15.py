# Ülesanne 15
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for rida in range(10):
        for veerg in range(10):
            print(veerg, end=" ")
        print()
elif valik == "2":
    # while
    rida = 0
    while rida < 10:
        veerg = 0
        while veerg < 10:
            print(veerg, end=" ")
            veerg += 1
        print()
        rida += 1
elif valik == "3":
    # while True
    rida = 0
    while True:
        veerg = 0
        while True:
            print(veerg, end=" ")
            veerg += 1
            if veerg >= 10:
                break
        print()
        rida += 1
        if rida >= 10:
            break
