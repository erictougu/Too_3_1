# Ülesanne 19
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for i in range(35, 88):
        if i % 7 == 1 or i % 7 == 2 or i % 7 == 5:
            print(i, end=" ")
elif valik == "2":
    # while
    i = 35
    while i <= 87:
        if i % 7 == 1 or i % 7 == 2 or i % 7 == 5:
            print(i, end=" ")
        i += 1
elif valik == "3":
    # while True
    i = 35
    while True:
        if i % 7 == 1 or i % 7 == 2 or i % 7 == 5:
            print(i, end=" ")
        i += 1
        if i > 87:
            break
print()
