# Ülesanne 6
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

neg = 0
pos = 0
nullid = 0

try:
    N = int(input("Sisesta N: "))
    if N < 1:
        print("N peab olema vähemalt 1.")
    else:
        if valik == "1":
            # for
            for i in range(N):
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv < 0:
                        neg += 1
                    elif arv > 0:
                        pos += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Viga!")
        elif valik == "2":
            # while
            i = 0
            while i < N:
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv < 0:
                        neg += 1
                    elif arv > 0:
                        pos += 1
                    else:
                        nullid += 1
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
                        neg += 1
                    elif arv > 0:
                        pos += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Viga!")
                i += 1
                if i >= N:
                    break
        print(f"Negatiivseid: {neg}, positiivseid: {pos}, nulle: {nullid}")
except ValueError:
    print("Viga!")
