from data.banco import contatos

def adicionar(contato):
    contatos.append(contato)


def listar():
    return contatos


def buscar(nome):
    for c in contatos:
        if c["nome"].lower() == nome.lower():
            return c
    return None


def remover(nome):
    for c in contatos:
        if c["nome"].lower() == nome.lower():
            contatos.remove(c)
            return True
    return False