opcao = ''
listas = []

while True:
    print("--------------------------------------")
    print("Menu - Comidas")
    print("{1} - Adicionar ")
    print("{2} - Listar os items ")
    print("{3} - Quantidade de elementos ")
    print("{0} - Sair ")
    opcao = input("Escolha a opção desejada : ")
    if opcao == '1' :
        batata = input("🍞 - Digite um carboidrato : ").lower()
        carne = input("🐮 - Digite uma proteína : ").lower()
        azeite = input("🧈 - Digite uma gordura: ").lower()
        salada = input("🥬 - Digite um alimento com fibra: ").lower()
        print("Todos os alimentos foram adicionados ")
        comida = {}
        comida[batata] = "Carboidrato"
        comida[carne] = "Proteína"
        comida[azeite] = "Gordura"
        comida[salada] = "Fibra"
        listas.append(batata)
        listas.append(carne)
        listas.append(azeite)
        listas.append(salada)
    elif opcao == '2' :
        print("O dicionário possui : ")
        print("-----------------------------------")
        for chave,valor in comida.items():
            print(f"{chave} = {valor}")
    elif opcao == '3' :
        print(f"A quantidade de elementos na lista é {len(listas)}")
    elif opcao == '0' :
        print("Saiu ")
        break
    else:
        print("Opção inválida")