def calcular_imc():
    peso = float(input("Digite seu peso : "))
    altura = float(input("Digite sua altura : "))
    conta = altura * altura
    conta2 = peso / conta
    if conta2 <= 18.5:
        print("Você está na magreza")
    elif conta2 > 18.6 and conta2 <= 24.9:
        print("Você está normal")
    elif conta2 >= 25 and conta2 <= 29.9:
        print("Você está em sobrepeso")
    else:
        print("Você está imenso")
calcular_imc()  
    