def ler_int(msg):
    while True:
        valor = input(msg)

        if valor.isdigit():
            return int(valor)

        print("Digite apenas números")


def pausar():
    input("\nPressione ENTER para continuar...")