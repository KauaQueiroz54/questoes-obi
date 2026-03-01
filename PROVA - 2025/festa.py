e = int(input())
s = int(input())
l = int(input())

ordem = []

ordem.append(e)
ordem.append(s)
ordem.append(l)

ordem.sort()

print((ordem[-1] - ordem[0] )* 2)