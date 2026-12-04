# Ülesanne 23
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    a = float(input("Sisesta keskpunkti a: "))
    b = float(input("Sisesta keskpunkti b: "))
    R = float(input("Sisesta raadius R: "))
    N = int(input("Sisesta punktide arv N: "))
    sees = 0

    if valik == "1":
        # for
        for i in range(N):
            try:
                x = float(input(f"Punkt {i+1} x: "))
                y = float(input(f"Punkt {i+1} y: "))
                if (x - a) ** 2 + (y - b) ** 2 <= R ** 2:
                    sees += 1
            except ValueError:
                print("Viga!")
    elif valik == "2":
        # while
        i = 0
        while i < N:
            try:
                x = float(input(f"Punkt {i+1} x: "))
                y = float(input(f"Punkt {i+1} y: "))
                if (x - a) ** 2 + (y - b) ** 2 <= R ** 2:
                    sees += 1
            except ValueError:
                print("Viga!")
            i += 1
    elif valik == "3":
        # while True
        i = 0
        while True:
            if i >= N:
                break
            try:
                x = float(input(f"Punkt {i+1} x: "))
                y = float(input(f"Punkt {i+1} y: "))
                if (x - a) ** 2 + (y - b) ** 2 <= R ** 2:
                    sees += 1
            except ValueError:
                print("Viga!")
            i += 1

    print(f"Ringi sees on {sees} punkti.")
except ValueError:
    print("Viga!")
