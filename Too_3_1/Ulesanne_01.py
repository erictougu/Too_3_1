# Ülesanne 1
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

taisarvud = 0

if valik == "1":
    # for
    for i in range(15):
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv.is_integer():
                taisarvud += 1
        except ValueError:
            print("Viga!")
elif valik == "2":
    # while
    i = 0
    while i < 15:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv.is_integer():
                taisarvud += 1
        except ValueError:
            print("Viga!")
        i += 1
elif valik == "3":
    # while True
    i = 0
    while True:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv.is_integer():
                taisarvud += 1
        except ValueError:
            print("Viga!")
        i += 1
        if i >= 15:
            break

print(f"Täisarve kokku: {taisarvud}")
