# Ülesanne 2
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

summa = 0
try:
    A = int(input("Sisesta arv A: "))
    if A < 1:
        print("A peab olema vähemalt 1.")
    else:
        if valik == "1":
            # for
            for i in range(1, A + 1):
                summa += i
        elif valik == "2":
            # while
            i = 1
            while i <= A:
                summa += i
                i += 1
        elif valik == "3":
            # while True
            i = 1
            while True:
                summa += i
                i += 1
                if i > A:
                    break
        print(f"Summa: {summa}")
except ValueError:
    print("Viga!")
