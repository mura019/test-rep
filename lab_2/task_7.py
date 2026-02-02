a = int(input())
n = list(map(int, input().split()))

m = n[0]
p = 1

for i in range(1, a):
    if n[i] > m:
        m = n[i]
        p = i+1

print(p)
