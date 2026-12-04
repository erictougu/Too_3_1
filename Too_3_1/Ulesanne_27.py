# Ülesanne 27
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for a in range(10, 100):
        for b in range(10, 100):
            ab = a * 100 + b
            ba = b * 100 + a
            if ab % 99 == 0 and ba % 49 == 0:
                print(f"A={a}, B={b}")
elif valik == "2":
    # while
    a = 10
    while a < 100:
        b = 10
        while b < 100:
            ab = a * 100 + b
            ba = b * 100 + a
            if ab % 99 == 0 and ba % 49 == 0:
                print(f"A={a}, B={b}")
            b += 1
        a += 1
elif valik == "3":
    # while True
    a = 10
    while True:
        b = 10
        while True:
            ab = a * 100 + b
            ba = b * 100 + a
            if ab % 99 == 0 and ba % 49 == 0:
                print(f"A={a}, B={b}")
            b += 1
            if b >= 100:
                break
        a += 1
        if a >= 100:
            break
