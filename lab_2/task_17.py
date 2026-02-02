n = int(input())
a = [input().strip() for _ in range(n)]

s = 0

for i in a:
    if a.count(i) == 3:
        s+=1

print(s // 3)
