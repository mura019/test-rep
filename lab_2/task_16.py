n = int(input())
a = list(map(int, input().split()))

s = set()

for i in a:
    if i in s:
        print("NO")
    else:
        print("YES")
        s.add(i)
