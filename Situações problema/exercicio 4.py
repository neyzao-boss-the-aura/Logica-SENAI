import random

print("Aoba, bão ou não ? você está jogando Posituaive ou Negatuaive")
conta = 0
print()
print("Funciona assim se você escolher par, e a soma do meu número com o seu, for par você ganha")
print()
opcao = ""
while opcao != "0":
    print("[0] Sair")
    print("[1] Jogar")
    opcao = input("Informe a opção escolhida: ")
    par_impar = input("Escolha par ou ímpar: ")
    num_aleatorio = random.randint(0, 5)
    if opcao == "1":
        while True:
           try:
               seu_numero = float(input("Digite um numero de 0 a 5: "))
             
               if seu_numero > 5 or seu_numero < 0:
                   raise Exception
               else:
                   break
           except Exception:
                print("Insira um numero válido(um numero de 0 a 5). Ex: 3")
   
    resultado = seu_numero + num_aleatorio          
    print(f"A soma é igual á {resultado} ")
    if resultado == 1:
         print("impar ganhou")
    elif  resultado == 3:
         print("impar ganhou")
    elif  resultado == 5:
         print("impar ganhou")
    elif  resultado == 7:
         print("impar ganhou")
    elif  resultado == 9:
         print("impar ganhou")
    elif  resultado == 4:
         print("par ganhou")
    elif  resultado == 6:
         print("par ganhou")
    elif  resultado == 8:
         print("par ganhou")
    elif  resultado == 10:
         print("par ganhou")
    elif  resultado == 2:
         print("par ganhou")
    elif  resultado == 0:
         print("par ganhou")
