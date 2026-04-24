produto = str(input("Digite o nome do produto : "))
preco = float(input("Digite o preço do produto : "))
desconto = preco / 20
valor = preco - desconto
print(f"O novo preço do produto é {valor}")