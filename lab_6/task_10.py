n = int(input().strip())
num = list(map(int, input().split()))

s = sum(map(bool, num))

print(s)