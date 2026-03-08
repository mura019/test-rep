n = int(input().strip())
num = list(map(int, input().split()))

s = sorted(set(num))

print(" ".join(map(str, s)))
