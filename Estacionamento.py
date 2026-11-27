CAPACIDADE = 20
VALOR_HORA = 8.00

estacionados = 0
faturamento = 0.0
opcao = ""


def entrada():
    global estacionados

    placa = input("Digite a placa: ")

    if estacionados < CAPACIDADE:
        estacionados += 1
        print("Entrada registrada para", placa)
    else:
        print("Estacionamento lotado!")


def saida():
    global estacionados, faturamento

    if estacionados > 0:
        placa = input("Digite a placa: ")
        horas = int(input("Quantas horas ficou estacionado? "))

        valor = horas * VALOR_HORA

        print("Veiculo:", placa)
        print("Valor a pagar: R$", valor)

        estacionados -= 1
        faturamento += valor
    else:
        print("Estacionamento vazio!")


while opcao != "0":
    print("\n=== SISTEMA DE ESTACIONAMENTO ===")
    print("1 - Entrada")
    print("2 - Saida")
    print("3 - Vagas disponiveis")
    print("4 - Faturamento")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        entrada()

    elif opcao == "2":
        saida()

    elif opcao == "3":
        print("Vagas disponiveis:", CAPACIDADE - estacionados)
        print("Veiculos estacionados:", estacionados)

    elif opcao == "4":
        print("Faturamento: R$", faturamento)

    elif opcao == "0":
        print("Programa encerrado.")

    else:
        print("Opcao invalida!")