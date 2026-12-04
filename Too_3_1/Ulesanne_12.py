# Ülesanne 12
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    N = int(input("Sisesta niidukite arv N: "))
    m = float(input("Sisesta esimese niiduki aeg tundides m: "))
    if N < 1 or m < 0:
        print("Vigased andmed.")
    else:
        kogu_aeg = 0
        if valik == "1":
            # for
            for i in range(N):
                kogu_aeg += m + i * (10 / 60)
        elif valik == "2":
            # while
            i = 0
            while i < N:
                kogu_aeg += m + i * (10 / 60)
                i += 1
        elif valik == "3":
            # while True
            i = 0
            while True:
                kogu_aeg += m + i * (10 / 60)
                i += 1
                if i >= N:
                    break
        print(f"Kokku töötati: {round(kogu_aeg, 2)} tundi")
except ValueError:
    print("Viga!")
