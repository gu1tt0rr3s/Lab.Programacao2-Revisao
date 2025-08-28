produtos = []

while True:
    nome = input("Digite o nome do produto: ")
    if nome == "fim":
        break
    preco = input("Digite o preço do produto: ")

    produto = {
        "nome": nome,
        "preco": preco
    }
    produtos.append(produto)

for produto in produtos:
    print(f"{produto["nome"]} - R${produto["preco"]}")