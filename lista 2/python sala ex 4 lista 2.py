a=float(input("Entre com o lado A: "))
b=float(input("Entre com o lado B: "))
c=float(input("Entre com o lado C: "))

if a+b>c and a+c> b and b+c> a:
    if a==b==c:
        print("Equilatero")
    elif a==b or a==c or b==c:
        print("Isosceles")
    else:
        print("Escaleno")
else:
    print("Os lados fornecidos nao formam um triangulo")