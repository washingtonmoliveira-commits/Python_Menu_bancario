menu = """
Escolha uma opção.

[1] Depositar
[2] Sacar    
[3] Extrato
[0] Sair

=> """

saldo = 0
limite = 1000  # --- ALTERAÇÃO DE PARÂMENTROS ---
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

 # --- MENSAGEM DE BOAS-VINDAS ADICIONADA AQUI ---
print("*" * 40)
print("\n   Bem-vindo ao nosso sistema bancário!\n")
print("*" * 40)


while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("\nOperação falhou! O valor informado é inválido.")

    elif opcao == "2":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("\nOperação falhou! Você não tem saldo suficiente.\n")

        elif excedeu_limite:
            print("\nOperação falhou! O valor do saque excede o limite.\n")

        elif excedeu_saques:
            print("\nOperação falhou! Número máximo de saques excedido.\n")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "3":
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == "0":
         print("\nObrigado por utilizar nosso sistema. Até logo!\n")  # --- MENSAGEM DE AGRADECIMENTO ADICIONADA AQUI ---
         break
        

    else:
        print("Opção inválida, por favor selecione novamente a opção desejada.")






