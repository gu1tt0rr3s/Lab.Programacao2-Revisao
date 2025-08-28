notas = []
for i in range(1, 4):
    nota = int(input(f"Digite a {i}ª nota: "))
    notas.append(nota)

soma = sum(notas)
media = soma / 3

if media >= 7:
    print(f"Sua média foi: {media:.2f}\nAprovado")
elif media < 7 and media >= 4:
    print(f"Sua média foi: {media:.2f}\nReposição")
else:
    print(f"Sua média foi: {media:.2f}\nReprovado ")