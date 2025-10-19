x=int(input("Entre com um numero entre 0 e 100: "))
chave=int(input("Entre com o numero chave: "))

if x>chave:
    a=x-chave
    print("resposta=", a)
else:
    a=chave-x
    print("resposta=", a)