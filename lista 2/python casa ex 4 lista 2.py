a=int(input("Entre com um numero A: "))
b=int(input("Entre com um numero B: "))
c=int(input("Entre com um numero C: "))

if a>b and b>c and a>c:
    print("A maior, B meio, C menor")
elif b>a and b>c and a>c:
    print("B maior, A meio, C menor")
elif b>a and b>c and c>a:
    print("B maior, C meio, A menor")
elif a>b and c>b and a>c:
    print("A maior, C meio, B menor")
elif c>b and c>a and a>b:
    print("C maior, A meio, B menor")
else:
    print("C maior,B meio, A menor")