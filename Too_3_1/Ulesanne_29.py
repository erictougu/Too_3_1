# Ülesanne 29
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for rida in range(9):
        for veerg in range(9):
            if veerg == 0 or rida == veerg:
                print("x", end=" ")
            else:
                print(0, end=" ")
        print()
elif valik == "2":
    # while
    rida = 0
    while rida < 9:
        veerg = 0
        while veerg < 9:
            if veerg == 0 or rida == veerg:
                print("x", end=" ")
            else:
                print(0, end=" ")
            veerg += 1
        print()
        rida += 1
elif valik == "3":
    # while True
    rida = 0
    while True:
        veerg = 0
        while True:
            if veerg == 0 or rida == veerg:
                print("x", end=" ")
            else:
                print(0, end=" ")
            veerg += 1
            if veerg >= 9:
                break
        print()
        rida += 1
        if rida >= 9:
            break
