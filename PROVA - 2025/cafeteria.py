a = int(input())
b = int(input())
c = int(input())
d = int(input())

quant = c - (2*d)

if a <= quant <= b:
    print("S")
elif a == b:
    quant = (c - a)%d
    if quant == 0:
        print('S')
    else:
        print('N')
elif a == 0:
    quant = c - b
    if quant%d == 0:
        print('S')
    else:
        print('N')
else:
    print("N")