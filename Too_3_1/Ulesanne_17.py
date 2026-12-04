# Ülesanne 17
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    arv = int(input("Sisesta arv: "))
    if valik == "1":
        # for
        for i in range(1, 10):
            print(f"{arv}*{i}={arv*i}")
    elif valik == "2":
        # while
        i = 1
        while i <= 9:
            print(f"{arv}*{i}={arv*i}")
            i += 1
    elif valik == "3":
        # while True
        i = 1
        while True:
            print(f"{arv}*{i}={arv*i}")
            i += 1
            if i > 9:
                break
except ValueError:
    print("Viga!")
