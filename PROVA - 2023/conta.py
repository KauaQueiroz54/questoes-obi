v = float(input())

a = float(input())
f = float(input())
p = float(input())

result = 0
contas = []

contas = [a, f, p]

contas.sort() # ordena do menor para o maior

for i in contas:
    if v >= i: # verifica se o valor inicial é maior que os das "contas"
        v -= i 
        result += 1

    
print(result)