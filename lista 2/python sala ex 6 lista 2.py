import math

a=int(input("Entre com o numero A: "))
b=int(input("Entre com o numero B: "))
c=int(input("Entre com o numero C: "))

D=(b*b)-(4*a*c)

if a<=0:
    print("Não ha conta")
elif D>0:
    x1=(-b+(math.sqrt(D)))/(2*a)
    x2=(-b-(math.sqrt(D)))/(2*a)
    print("As raízes sao: ""X1: ", x1, "X2: ", x2)
else:
    print("Nao ha resultado")