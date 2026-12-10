a=0
b=1
while True:
    try:
        tam=int(input("Digite o tamanho da sequencia: "))
        i=0
        while i<tam:
            print(a)
            c=a+b
            a=b
            b=c
            i+=1
        break
    except ValueError:
        print("Valor inválido!")