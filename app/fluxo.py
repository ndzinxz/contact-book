from app.menu import mostrar_menu
from utils.helpers import ler_int, pausar
from core.contatos import criar_contato
from core.operacoes import adicionar, listar, buscar, remover

def iniciar():
    while True:
        mostrar_menu()
        opcao = ler_int("Esolha: ")

        if opcao == 1:
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            contato = criar_contato(nome, telefone, email)
            print("Contato adicionado com sucesso!")
            adicionar(contato)

        elif opcao == 2:
            contatos = listar()
            if not contatos:
                print("Nenhum contato cadastrado.")
            else:
                for c in contatos:
                    print(f"\nNome: {c['nome']}")
                    print(f"Telefone: {c['telefone']}")
                    print(f"Email: {c['email']}")

        elif opcao == 3:
            nome = input("Digite o nome para buscar: ")
            contato = buscar(nome)
            if contato:
                print(f"\nNome: {contato['nome']}")
                print(f"Telefone: {contato['telefone']}")
                print(f"Email: {contato['email']}")
            else:
                print("Contato não encontrado.")

        elif opcao == 4:
            nome = input("Digite o nome para remover: ")
            if remover(nome):
                print("\nContato removido.")
            else:
                print("Contato não encontrado")

        elif opcao == 0:
            print("Saindo...")
            break

        else:
            print("Opção inválida. Tente novamente.")
            pausar()