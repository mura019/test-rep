n = int(input())
a = list(map(int, input().split()))

max_v = max(a)
min_v = min(a)

for i in range(n):
    if a[i] == max_v:
        a[i] = min_v

print(*a)
