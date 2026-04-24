#Para importar funções externas precisamos usar import
#from arquivo import nome_das_funcoes
from funcoes import calcular_idade_try

idade = calcular_idade_try()
sexo = str(input("Digite seu sexo - Homem ou Mulher : "))
if sexo == "Homem" and idade >= 65:
    print("Você pode se aposentar")
elif sexo == "Homem" and idade < 65:
    print("Você não pode se aposentar")
elif sexo == "Mulher" and idade >= 62:
    print("Você pode se aposentar")
elif sexo == "Mulher" and idade < 62:
    print("Você não pode se aposentar")

    