import os

# Constantes
LIMITE_SAQUES = 3
LIMITE_VALOR_SAQUE = 500.0

# Variáveis
saldo = 0.0
extrato = []
numero_saques = 0


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_titulo():
    print("=" * 40)
    print("        🏦 Banco de SC 🏦")
    print("=" * 40)


def depositar():
    global saldo, extrato
    valor = float(input("Informe o valor do depósito: "))
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R$ {valor:.2f}")
        print(f"✅ Depósito de R$ {valor:.2f} realizado com sucesso!")
    else:
        print("❌ Operação falhou! Valor inválido.")


def sacar():
    global saldo, extrato, numero_saques

    if numero_saques >= LIMITE_SAQUES:
        print("❌ Operação falhou! Número máximo de saques diários atingido.")
        return

    valor = float(input("Informe o valor do saque: "))

    if valor <= 0:
        print("❌ Operação falhou! Valor inválido.")
    elif valor > saldo:
        print("❌ Operação falhou! Saldo insuficiente.")
    elif valor > LIMITE_VALOR_SAQUE:
        print(f"❌ Operação falhou! O limite por saque é de R$ {LIMITE_VALOR_SAQUE:.2f}.")
    else:
        saldo -= valor
        extrato.append(f"Saque:    R$ {valor:.2f}")
        numero_saques += 1
        print(f"✅ Saque de R$ {valor:.2f} realizado com sucesso!")


def mostrar_extrato():
    print("\n=========== 📜 EXTRATO 📜 ===========")
    if not extrato:
        print("Não foram realizadas movimentações.")
    else:
        for movimento in extrato:
            print(movimento)
    print(f"\nSaldo atual: R$ {saldo:.2f}")
    print("======================================")


def menu():
    return input("""
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """)


# Programa principal
while True:
    limpar_tela()
    mostrar_titulo()

    opcao = menu().lower()

    if opcao == "d":
        depositar()
    elif opcao == "s":
        sacar()
    elif opcao == "e":
        mostrar_extrato()
    elif opcao == "q":
        print("Obrigado por utilizar o Banco de SC! 👋")
        break
    else:
        print("❌ Operação inválida. Tente novamente.")

    input("\nPressione ENTER para continuar...")
