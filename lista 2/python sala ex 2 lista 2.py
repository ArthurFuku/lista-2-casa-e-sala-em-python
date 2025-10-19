nota1=float(input("Entre com a nota 1: "))
nota2=float(input("Entre com a nota 2: "))

media=(nota1+nota2)/2

if media>=6.0:
    print("O aluno foi aprovado com media: ", media)
else:
    exame=float(input("Entre com o valor do exame: "))
    nova_media=(media+exame)/2
    if nova_media>=5.0:
        print("O aluno foi aprovado com media: ", nova_media)
    else:
        print("O aluno reprovou com media: ",nova_media)