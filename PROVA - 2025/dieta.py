n, m = list(map(int, input().split()))

quant1 = 0

for i in range(n):
    p, g, c= list(map(int, input().split()))
    quant = (p * 4)+ (g * 9) + (c * 4)
    quant1 += quant
quan_f = m - quant1

print(quan_f)

