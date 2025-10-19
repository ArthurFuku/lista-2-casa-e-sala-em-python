a=int(input("Entre com um numero A: "))
b=int(input("Entre com um numero B: "))
c=int(input("Entre com um numero C: "))

if a%2==0 and a%3==0:
    print("A:", a,"eh divisivel por 2 e 3")
if b%2==0 and b%3==0:
    print("B:", b,"eh divisivel por 2 e 3")
if c%2==0 and c%3==0:
    print("C:", c,"eh divisivel por 2 e 3")
else:
    print("Nao eh divisivel")
