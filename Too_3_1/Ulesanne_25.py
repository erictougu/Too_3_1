# Ülesanne 25
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    N = int(input("Sisesta N: "))
    kogus = 0
    if N < 1:
        print("N peab olema vähemalt 1.")
    else:
        if valik == "1":
            # for
            for i in range(1, N + 1):
                if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
                    kogus += 1
        elif valik == "2":
            # while
            i = 1
            while i <= N:
                if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
                    kogus += 1
                i += 1
        elif valik == "3":
            # while True
            i = 1
            while True:
                if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
                    kogus += 1
                i += 1
                if i > N:
                    break
        print(f"Kogus: {kogus}")
except ValueError:
    print("Viga!")
