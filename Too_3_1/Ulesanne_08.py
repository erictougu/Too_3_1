# Ülesanne 8
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

if valik == "1":
    # for
    for toll in range(1, 21):
        print(f"{toll} tolli = {toll * 2.5} cm")
elif valik == "2":
    # while
    toll = 1
    while toll <= 20:
        print(f"{toll} tolli = {toll * 2.5} cm")
        toll += 1
elif valik == "3":
    # while True
    toll = 1
    while True:
        print(f"{toll} tolli = {toll * 2.5} cm")
        toll += 1
        if toll > 20:
            break
