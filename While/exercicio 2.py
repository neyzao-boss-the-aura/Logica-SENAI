#Exercício 2
valor_1 = 0
valor_total = 0
n_despesa = 0
opcoes = ""
while opcoes != "0":
    print("{1} - Adicionar despesa")
    print("{2} - Despesas e valor total")
    print("{3} - Dividir com mais pessoas")
    print("{0} - Sair")
    opcoes = input("Digite a opção : ")
    if opcoes == "1":
        valor_1 = float(input("Digite a despesa : "))
        valor_total = valor_total + valor_1
        n_despesa = n_despesa + 1
    elif opcoes == "2":
        print(f"Sua despesa total é {valor_total}R$ e você tem {n_despesa} despesa")
    elif opcoes == "3":
        pessoas = int(input("Vai rachar em quantos ? "))
        conta = valor_total / pessoas
        print(f"Vai dar {conta} para cada")

            