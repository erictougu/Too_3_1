# Ülesanne 7
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    A = int(input("Sisesta A: "))
    B = int(input("Sisesta B: "))
    K = int(input("Sisesta K: "))
    if K == 0:
        print("Nulliga ei saa jagada.")
    else:
        if A > B:
            abi = A
            A = B
            B = abi
        if valik == "1":
            # for
            for i in range(A, B + 1):
                if i % K == 0:
                    print(i, end=" ")
        elif valik == "2":
            # while
            i = A
            while i <= B:
                if i % K == 0:
                    print(i, end=" ")
                i += 1
        elif valik == "3":
            # while True
            i = A
            while True:
                if i % K == 0:
                    print(i, end=" ")
                i += 1
                if i > B:
                    break
        print()
except ValueError:
    print("Viga!")
