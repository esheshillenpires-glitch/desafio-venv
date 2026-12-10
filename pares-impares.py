lista = []

tam = int(input("Digite o tamanho da lista de numeros:"))

for i in range(tam):
    n=int(input("Digite um numero: "))
    lista.append(n)

lista_par=[]
lista_impar=[]

for i in range(1,tam+1):
    if i%2==0:
        lista_par.append(i)
    else:
        lista_impar.append(i)

print(lista)
print(lista_par)
print(lista_impar)