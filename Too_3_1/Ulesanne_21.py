# Ülesanne 21
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

arvud = []

if valik == "1":
    # for
    for i in range(10):
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv < 0:
                arv = abs(arv)
            arvud.append(arv)
        except ValueError:
            print("Viga!")
elif valik == "2":
    # while
    i = 0
    while i < 10:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv < 0:
                arv = abs(arv)
            arvud.append(arv)
        except ValueError:
            print("Viga!")
        i += 1
elif valik == "3":
    # while True
    i = 0
    while True:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv < 0:
                arv = abs(arv)
            arvud.append(arv)
        except ValueError:
            print("Viga!")
        i += 1
        if i >= 10:
            break

print("Arvud:", arvud)
