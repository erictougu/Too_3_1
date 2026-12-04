# Ülesanne 4
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for i in range(10, 21):
        print(f"{i} ruut on {i**2}")
elif valik == "2":
    # while
    i = 10
    while i <= 20:
        print(f"{i} ruut on {i**2}")
        i += 1
elif valik == "3":
    # while True
    i = 10
    while True:
        print(f"{i} ruut on {i**2}")
        i += 1
        if i > 20:
            break
