# Agenda de Contatos

Uma aplicação simples de linha de comando para gerenciar uma agenda de contatos, desenvolvida em Python. Permite adicionar, listar, buscar e remover contatos de forma fácil e intuitiva.

## Funcionalidades

- **Adicionar Contato**: Insira nome, telefone e e-mail para adicionar um novo contato.
- **Listar Contatos**: Visualize todos os contatos cadastrados.
- **Buscar Contato**: Encontre um contato específico pelo nome.
- **Remover Contato**: Exclua um contato da agenda pelo nome.
- **Interface Simples**: Menu interativo em português para facilitar o uso.

## Pré-requisitos

- Python 3.6 ou superior instalado no sistema.

## Instalação

1. Clone o repositório:
   ```
   git clone https://github.com/seu-usuario/contact-book.git
   ```

2. Navegue até o diretório do projeto:
   ```
   cd contact-book
   ```

3. Execute o programa:
   ```
   python main.py
   ```

## Uso

Após executar o programa, você verá o menu principal:

```
====== AGENDA DE CONTATOS ======
1 - Adicionar contato
2 - Listar contatos
3 - Buscar contato
4 - Remover contato
0 - Sair
```

- Escolha uma opção digitando o número correspondente.
- Siga as instruções na tela para inserir os dados necessários.

**Nota**: Os dados são armazenados apenas em memória e serão perdidos ao fechar o programa. Não há persistência de dados neste momento.

## Estrutura do Projeto

```
contact-book/
├── main.py                 # Ponto de entrada da aplicação
├── app/
│   ├── __init__.py
│   ├── fluxo.py            # Lógica principal do fluxo da aplicação
│   └── menu.py             # Exibição do menu
├── core/
│   ├── __init__.py
│   ├── contatos.py         # Função para criar contatos
│   └── operacoes.py        # Operações CRUD (adicionar, listar, buscar, remover)
├── data/
│   ├── __init__.py
│   └── banco.py            # Armazenamento de dados (lista em memória)
└── utils/
    ├── __init__.py
    └── helpers.py          # Funções auxiliares (leitura de inteiros, pausa)
```

## Tecnologias Utilizadas

- **Python**: Linguagem de programação principal.
- **Estrutura Modular**: Organização do código em módulos para melhor manutenção.

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## Licença

Este projeto é de uso pessoal e não possui licença específica.
