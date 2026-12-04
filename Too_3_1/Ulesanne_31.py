# Ülesanne 31
print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

try:
    K = int(input("Sisesta kotlettide arv K: "))
    M = int(input("Sisesta pannile mahtuv arv M: "))
    if K < 0 or M < 1:
        print("Vigased andmed.")
    else:
        pannid = 0
        jaak = K
        if valik == "1":
            # for
            for i in range(M, K + 1, M):
                pannid += 1
                jaak -= M
        elif valik == "2":
            # while
            while jaak >= M:
                jaak -= M
                pannid += 1
        elif valik == "3":
            # while True
            while True:
                if jaak < M:
                    break
                jaak -= M
                pannid += 1
        print(f"Täis panne: {pannid}, viimasele pannile jääb: {jaak}")
except ValueError:
    print("Viga!")
