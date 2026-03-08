n = int(input())
a = []
for i in range(n): 
    s = input().strip() 
    a.append(s)

for s in sorted(set(a)):
    print(s, a.index(s) + 1)
