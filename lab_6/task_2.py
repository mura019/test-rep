n = int(input().strip())
num = list(map(int, input().split()))
s = 0
for i in range(n):
    if num[i] % 2 == 0:
        s+=1

print(s)
