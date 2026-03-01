N = int(input())

nomes = ""
max_val = 0

for i in range(N):
    C = input()
    V = int(input())

    if V > max_val:
        max_val = V
        nomes = C

print(nomes)
print(max_val)