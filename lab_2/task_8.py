a = int(input())
s = 1

for i in range(0, a):
    if 2**i > a:
        s = i
        break

for i in range(0, s):
    print(2**i, end=" ")