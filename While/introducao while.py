#Loop infinito
#break interrompe o loop
while True:
    print("Bom dia")
    break

#Loop condicional
opcao = "3"
while opcao != "3":
    print("Escolha uma opção")
    print("{1} - somar")
    print("{2} - Subtrair")
    print("{3} - Sair")
    opcao = input("Digite a opção : ")
    if opcao == "1":
        print("Somei")
    elif opcao == "2":
        print("Subtrai")
        
#Exercício 1 
        
n = int(input("Digite um número : "))
while n >= 1:
    print(n)
    n = n - 1

