opcao = ""
listas = []
while True:
    while opcao != "0":
        print("{1} - Cadastro novo ")
        print("{2} - Ver a lista em ordem alfabética ")
        print("{3} - Ver a quantidade de inscritos ")
        print("{4} - Verificar se a lista contem um nome ")
        print("{0} - Sair ")
        opcao = input("Que opção você escolhe ? ")
        if opcao == "1":
            nome = input("Qual nome você deseja cadastrar ? ")
            print("------------------------------------")
            if nome in listas:
                print("Esse nome já está na lista, não pode ser cadastrado")
                print("----------------------------------")
                break
            else:
                listas.append(nome.capitalize())
            print("Nome cadastrado")
            print("-----------------------------------")
        elif opcao == "2":
            print("--------------------------------")
            print("Os nomes da lista são: ")
            listas.sort()
            for lista in listas:
                print(listas)
                print("--------------------------------")
        elif opcao == "3":
            print("---------------------------------------")
            print(f"A lista possui {len(listas)} elemento(s) ")
            print("Os elementos são : ")
            for lista, n in enumerate (listas):
                print(f"{lista} - {n}")
            print("---------------------------------------")
        elif opcao == "4":
            verific = input("Qual nome deseja verificar ? ")
            if verific in listas:
                nome1 = input("Nome encontrado, deseja removê-lo ? (s/n) ")
                if nome1.lower() == "s":
                    listas.remove(verific)
                    print("--------------------------------")
                    print("O nome foi removido")
                    print("--------------------------------")
                else:
                    print("--------------------------------")
                    print("O nome não foi removido")
                    print("--------------------------------")
                    break
            else:
                nome2 = input("O nome inserido não está na lista, deseja adicioná-lo ? (s/n) ")
                if nome2.lower() == "s":
                    listas.append(nome2.capitalize())
                    print("--------------------------------")
                    print("O nome foi adicionado")
                    print("--------------------------------")
                else:
                    print("--------------------------------")
                    print("O nome não foi adicionado")
                    print("--------------------------------")
                    break
        elif opcao == "0":
            print ("Saindo")
        else:
            print("----------------------------------")
            print("Opção incorreta")

            
