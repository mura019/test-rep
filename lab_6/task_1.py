n = int(input().strip())
num = list(map(int, input().split()))
s = 0
for i in range(n):
    s+=num[i]**2

print(s)
