import math
raiz = 0
numero = 0
quadrado = 0
cubo = 0
tabuada = 0
while numero != "0":
    print("{1} - raiz_quadrada")
    print("{2} - quadrado")
    print("{3} - cubo")
    print("{4} - tabuada")
    print("{0} - sair")
    numero1 = float(input("Selecione o número desejado : "))
    numero = float(input("Qual o número para a conta ? "))
    if numero1 == 1:
       raiz = math.sqrt(numero)
       print(f"A raiz de {numero} é {raiz}")
    elif numero1 == 0:
        break 
    elif numero1 == 2:
        quadrado = numero ** 2
        print(f"O número ao quadrado é {quadrado}")
    elif numero1 == 3:
        cubo = numero * numero * numero 
        print(f"O número ao cubo é {cubo}")
    elif numero1 == 4:
        tabuada = numero * 1
        tabuada2 = numero * 2
        tabuada3 = numero * 3
        tabuada4 = numero * 4
        tabuada5 = numero * 5
        tabuada6 = numero * 6
        tabuada7 = numero * 7
        tabuada8 = numero * 8
        tabuada9 = numero * 9
        tabuada10 = numero * 10
        print(f"A tabuada do número é {tabuada}| {tabuada2}| {tabuada3}| {tabuada4}| {tabuada5}| {tabuada6}| {tabuada7}| {tabuada8}| {tabuada9}| {tabuada10}")
    