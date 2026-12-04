# Ülesanne 24
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    N = int(input("Sisesta õpilaste arv N: "))
    if N < 1:
        print("N peab olema vähemalt 1.")
    else:
        summa = 0
        if valik == "1":
            # for
            for i in range(N):
                pikkus = float(input(f"Sisesta {i+1}. õpilase pikkus: "))
                summa += pikkus
        elif valik == "2":
            # while
            i = 0
            while i < N:
                pikkus = float(input(f"Sisesta {i+1}. õpilase pikkus: "))
                summa += pikkus
                i += 1
        elif valik == "3":
            # while True
            i = 0
            while True:
                pikkus = float(input(f"Sisesta {i+1}. õpilase pikkus: "))
                summa += pikkus
                i += 1
                if i >= N:
                    break
        print(f"Keskmine pikkus: {round(summa / N, 2)}")
except ValueError:
    print("Viga!")
