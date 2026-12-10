a=0
b=1
tam = int(input("Digite o tamanho da sequência: "))
print(a)
print(b)
for i in range(tam):
    c=a+b
    a=b
    b=c
    print(c)