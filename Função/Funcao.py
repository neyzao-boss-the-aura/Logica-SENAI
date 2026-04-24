def calcular_idade_try():
    while True:
        try:
            nascimento = int(input("Qual o seu ano de nascimento : "))
            if nascimento > ano:
                raise Exception 
            else:
                idade = ano - nascimento
            return idade
        except ValueError:
            print("Digite apenas números. Ex: 1990 ")
        except Exception:
            print("Digite um ano menor que esse ")