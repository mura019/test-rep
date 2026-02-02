n = int(input())

for i in range(0, 10**8):
    if n == 2**i:
        print("YES")
        break
    elif n < 2**i:
        print("NO")
        break