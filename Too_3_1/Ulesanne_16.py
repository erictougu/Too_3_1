# Ülesanne 16
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for rida in range(1, 10):
        for veerg in range(1, 10):
            if rida == veerg:
                print(rida, end=" ")
            else:
                print(0, end=" ")
        print()
elif valik == "2":
    # while
    rida = 1
    while rida <= 9:
        veerg = 1
        while veerg <= 9:
            if rida == veerg:
                print(rida, end=" ")
            else:
                print(0, end=" ")
            veerg += 1
        print()
        rida += 1
elif valik == "3":
    # while True
    rida = 1
    while True:
        veerg = 1
        while True:
            if rida == veerg:
                print(rida, end=" ")
            else:
                print(0, end=" ")
            veerg += 1
            if veerg > 9:
                break
        print()
        rida += 1
        if rida > 9:
            break
