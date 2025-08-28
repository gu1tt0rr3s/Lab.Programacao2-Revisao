numero = int(input("Digite um número inteiro: "))

pares = []
impar = []

for i in range(numero):
    if i % 2 ==0:
        pares.append(str(i+2))
    elif i % 2 != 0:
        impar.append(str(i))

print(f"Números pares até {numero}: {", ".join(pares)}")
print(f"Números ímpares até {numero}: {", ".join(impar)}")
