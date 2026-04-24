#Como criar uma função
#Estrutura
#def nome ():

def exibir_saudação():
    print("Bom dia")
def solicitar_nome():
    nome = input("Digite seu nome : ")
    return nome
print(solicitar_nome())
#exibir_saudação()
#Usar o return quando precisar utilizar aquela informação 
def somar():
    num1 = float(input("Digite um número : "))
    num2 =float(input("Digite outro número :"))
    resultado = num1 + num2
    return resultado
print(somar())

#Não usar quando só precisar informar a informação
def somar():
    num1 = float(input("Digite um número : "))
    num2 =float(input("Digite outro número : "))
    conta = num1 + num2
print(f"O resultado é {conta}")
print(somar())

#Usamos parâmetro para informar valores externos
#Usamos a virgula para separar os parâmetros
def somar (num1, num2):
    resultado = num1 + num2
    return resultado
print(somar(5, 8))
    
    