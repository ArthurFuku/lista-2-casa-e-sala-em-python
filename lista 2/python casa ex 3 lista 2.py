a=float(input("Entre com a nota: "))

b=int(a)
x=a-b

if x>0.5:
    AR=b+1
    print("A nota eh agora:", AR)
else:
    AR=b
    print("A nota eh agora:", AR)