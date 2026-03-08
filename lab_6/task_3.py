n = int(input().strip())
words = input().split()
s = " ".join(f"{i}:{w}" for i, w in enumerate(words))

print(s)
