nascimento = int(input("Qual seu ano de nascimento ? "))
estudante = str(input("Você é estudante ? (apenas Sim ou Não) "))
idade = 2026 - nascimento
if idade >= 60 or estudante == "Sim":
    print("Você paga meia-entrada")
else:
    print("Você paga a entrada inteira")