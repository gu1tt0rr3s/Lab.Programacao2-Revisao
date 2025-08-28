produtos = [
    {
        "nome": "Camisa",
        "preco": "120"
    },
    {
        "nome": "Casaco",
        "preco": "200"
    }
]

for produto in produtos:
    print(f"{produto['nome']} - R${produto['preco']}")