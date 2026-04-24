#Criar um dicionário
#"chave":"Valor"
print("Agora é com você, cadastre a sua comida ")
print("--------------------------------------------")
batata = input("Digite um carboidrato : ").lower()
carne = input("Digite uma proteína : ").lower()
azeite = input("Digite uma gordura: ").lower()
salada = input("Digite um alimento com fibra: ").lower()
sal = input("Digite sal ")
valor = input("Valor do sal ")
comida = {}

comida[batata] = "Carboidrato"
comida[carne] = "Proteína"
comida[azeite] = "Gordura"
comida[salada] = "Fibra"
#Adicionar campo/característica
comida[sal] = valor
#Exibir a lista
for chave,valor in comida.items():
   print(f"{comida}")
    
#Exibir um só item
#print(comida["carne"])

