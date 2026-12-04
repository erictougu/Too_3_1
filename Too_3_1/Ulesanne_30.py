# Ülesanne 30
from random import *

print("1. for")
print("2. while")
print("3. while True")
valik = input("Vali tsükkel: ")

M = randint(1, 20)
N = randint(1, 20)
print(f"M = {M}, N = {N}")

if valik == "1":
    # for
    if N <= M:
        for i in range(N, M + 1):
            print(i, end=" ")
    else:
        for i in range(N, M - 1, -1):
            print(i, end=" ")
    print()

    if M <= N:
        for i in range(M, N + 1):
            print(i, end=" ")
    else:
        for i in range(M, N - 1, -1):
            print(i, end=" ")
    print()
elif valik == "2":
    # while
    i = N
    if N <= M:
        while i <= M:
            print(i, end=" ")
            i += 1
    else:
        while i >= M:
            print(i, end=" ")
            i -= 1
    print()

    i = M
    if M <= N:
        while i <= N:
            print(i, end=" ")
            i += 1
    else:
        while i >= N:
            print(i, end=" ")
            i -= 1
    print()
elif valik == "3":
    # while True
    i = N
    while True:
        print(i, end=" ")
        if i == M:
            break
        if N < M:
            i += 1
        else:
            i -= 1
    print()

    i = M
    while True:
        print(i, end=" ")
        if i == N:
            break
        if M < N:
            i += 1
        else:
            i -= 1
    print()
