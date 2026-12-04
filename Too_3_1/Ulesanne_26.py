# Ülesanne 26
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for a in range(10, 100):
        for b in range(10, 100):
            arv = a * 100 + b
            if arv % (a * b) == 0:
                print(f"A={a}, B={b}, arv={arv}")
elif valik == "2":
    # while
    a = 10
    while a < 100:
        b = 10
        while b < 100:
            arv = a * 100 + b
            if arv % (a * b) == 0:
                print(f"A={a}, B={b}, arv={arv}")
            b += 1
        a += 1
elif valik == "3":
    # while True
    a = 10
    while True:
        b = 10
        while True:
            arv = a * 100 + b
            if arv % (a * b) == 0:
                print(f"A={a}, B={b}, arv={arv}")
            b += 1
            if b >= 100:
                break
        a += 1
        if a >= 100:
            break
