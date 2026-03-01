N1 = int(input())
N = []
soma = 0
for _ in range(N1):
    numero = int((input()))
    if numero == 0:
        if N:
            ultimo_numero = N.pop()
            soma -= ultimo_numero
    else:
        soma += numero
        N.append(numero)
print(soma)

