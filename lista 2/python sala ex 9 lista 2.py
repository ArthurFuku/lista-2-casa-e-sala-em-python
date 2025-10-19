a=int(input("Entre com um numero A: "))
b=int(input("Entre com um numero B: "))

if a%4==0 and a%5==0:
    print("A:", a,"eh divisivel por 4 e 5")
if b%4==0 and b%5==0:
    print("B:", b,"eh divisivel por 4 e 5")
else:
    print("Nao eh divisivel")