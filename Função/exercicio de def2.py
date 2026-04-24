def calcular(celsius):
    kelvin = celsius + 273
    return kelvin

def calcular2(celsius):
    fahrenheit = celsius * 1.8 + 32
    return fahrenheit

temperatura = float(input("Digite a temperatura em graus célsius : "))

print(f"Essa temperatura em kelvins é {calcular(temperatura)} e em fahrenheit é {calcular2(temperatura)}")