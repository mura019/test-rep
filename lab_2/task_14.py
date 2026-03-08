n = int(input())
a = list(map(int, input().split()))

f = a[0]
m = a.count([0])

for num in a:
    c = a.count(num)
    if c > m or (c == m and num < f):
        m = c
        f = num

print(f)
