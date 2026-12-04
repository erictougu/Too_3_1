# Ülesanne 3
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

korrutis = 1
leiti = False

if valik == "1":
    # for
    for i in range(8):
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv > 0:
                korrutis *= arv
                leiti = True
        except ValueError:
            print("Viga!")
elif valik == "2":
    # while
    i = 0
    while i < 8:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv > 0:
                korrutis *= arv
                leiti = True
        except ValueError:
            print("Viga!")
        i += 1
elif valik == "3":
    # while True
    i = 0
    while True:
        try:
            arv = float(input(f"Sisesta {i+1}. arv: "))
            if arv > 0:
                korrutis *= arv
                leiti = True
        except ValueError:
            print("Viga!")
        i += 1
        if i >= 8:
            break

if leiti:
    print(f"Korrutis: {korrutis}")
else:
    print("Positiivseid arve ei olnud.")
