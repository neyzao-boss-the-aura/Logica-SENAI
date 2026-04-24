from datetime import datetime
tempo = (datetime.now().hour)
nome = str(input("Qual seu nome ? "))
def saudar_correto():
    return saudar_correto()
if tempo <= 5:
    print(f"Boa madrugada {nome}")
elif tempo > 5 and tempo < 12:
    print(f"Bom dia {nome}")
elif tempo >= 12 and tempo < 19:
    print(f"Boa tarde {nome}")
else:
    print("Boa noite {nome}")
