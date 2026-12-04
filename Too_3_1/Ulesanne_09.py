# Ülesanne 9
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    S = float(input("Sisesta summa S: "))
    N = int(input("Sisesta aastate arv N: "))
    if S < 0 or N < 0:
        print("Arvud ei saa olla negatiivsed.")
    else:
        summa = S
        if valik == "1":
            # for
            for i in range(N):
                summa = summa * 1.03
        elif valik == "2":
            # while
            i = 0
            while i < N:
                summa = summa * 1.03
                i += 1
        elif valik == "3":
            # while True
            i = 0
            while True:
                if i >= N:
                    break
                summa = summa * 1.03
                i += 1
        print(f"Lõppsumma: {round(summa, 2)} eurot")
except ValueError:
    print("Viga!")
