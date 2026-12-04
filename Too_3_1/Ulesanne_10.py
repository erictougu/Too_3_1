# Ülesanne 10
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for i in range(10):
        try:
            a = float(input(f"Paar {i+1}, esimene arv: "))
            b = float(input(f"Paar {i+1}, teine arv: "))
            if a > b:
                print(f"Suurem on {a}")
            elif b > a:
                print(f"Suurem on {b}")
            else:
                print("Arvud on võrdsed")
        except ValueError:
            print("Viga!")
elif valik == "2":
    # while
    i = 0
    while i < 10:
        try:
            a = float(input(f"Paar {i+1}, esimene arv: "))
            b = float(input(f"Paar {i+1}, teine arv: "))
            if a > b:
                print(f"Suurem on {a}")
            elif b > a:
                print(f"Suurem on {b}")
            else:
                print("Arvud on võrdsed")
        except ValueError:
            print("Viga!")
        i += 1
elif valik == "3":
    # while True
    i = 0
    while True:
        try:
            a = float(input(f"Paar {i+1}, esimene arv: "))
            b = float(input(f"Paar {i+1}, teine arv: "))
            if a > b:
                print(f"Suurem on {a}")
            elif b > a:
                print(f"Suurem on {b}")
            else:
                print("Arvud on võrdsed")
        except ValueError:
            print("Viga!")
        i += 1
        if i >= 10:
            break
