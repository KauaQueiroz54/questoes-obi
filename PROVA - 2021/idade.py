A = int(input())
B = int(input())
C = int(input())

while A > 100 or A < 5 or B > 100 or B < 5 or C > 100 or C < 5:
    A = int(input())
    B = int(input())
    C = int(input())
else:
    if (B > A > C) or (C> A > B):
        print(A)
    elif (C > B > A) or (A > B > C):
        print(B)
    else:
        print(C)