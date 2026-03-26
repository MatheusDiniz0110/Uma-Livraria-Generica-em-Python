from pessoa import Pessoa
from livro import Livro
from biblioteca import Biblioteca

biblioteca = Biblioteca()

while True:
    print("""
        =================================
        Bem-vindo à Biblioteca Virtual!
        =================================
        1. Cadastrar Cliente
        2. Cadastrar Livro
        3. Listar Clientes
        4. Listar Livros
        5. Emprestar Livro
        6. Devolver Livro
        7. Excluir Livro
        8. Excluir Cliente
        9. Buscar livro por título
        10. Sair
        =================================
          """)
    print()
    try:
        opcao = int(input("Digite a opção desejada: "))
        
        match opcao:
            case 1:
                # Lógica para cadastrar cliente
                nome = input("Digite o nome do cliente: ")
                idade = int(input("Digite a idade do cliente: "))
                cpf = input("Digite o CPF do cliente: ")
                ano_nascimento = input("Digite o ano de nascimento do cliente: ")
                email = input("Digite o email do cliente: ")
                telefone = input("Digite o telefone do cliente: ")
                cliente = Pessoa(nome, idade, cpf, ano_nascimento, email, telefone)
                biblioteca.adicionar_cliente(cliente)

            case 2:
                # Lógica para cadastrar livro
                titulo = input("Digite o título do livro: ")
                autor = input("Digite o autor do livro: ")
                ano_publicacao = int(input("Digite o ano de publicação do livro: "))
                isbn = int(input("Digite o ISBN do livro (Somente números): "))
                editora = input("Digite a editora do livro: ")
                numero_paginas = int(input("Digite o número de páginas do livro: "))
                livro = Livro(titulo, autor, ano_publicacao, isbn, editora, numero_paginas)
                biblioteca.adicionar_livro(livro) 

            case 3:
                # Lógica para listar clientes
                biblioteca.listar_clientes()

            case 4:
                # Lógica para listar livros
                biblioteca.listar_livros()

            case 5:
                # Lógica para emprestar livro
                for livro in biblioteca.livros:
                    print(livro)
                livro_id = int(input("Digite o ID do livro que deseja emprestar: "))
                for cliente in biblioteca.clientes:
                    print(cliente)
                cliente_id = int(input("Digite o ID do cliente que deseja emprestar o livro: "))

                biblioteca.emprestar_livro(livro_id, cliente_id)

            case 6:
                # Lógica para devolver livro
                biblioteca.listar_livros()
                livro_id = int(input("Digite o ID do livro que deseja devolver: "))
                biblioteca.devolver_livro(livro_id)

            case 7:
                # Lógica para excluir livro
                biblioteca.listar_livros()
                livro_id = int(input("Digite o ID do livro que deseja excluir: "))
                biblioteca.excluir_livro(livro_id)

            case 8:
                # Lógica para excluir cliente
                biblioteca.listar_clientes()
                cliente_id = int(input("Digite o ID do cliente que deseja excluir: "))
                biblioteca.excluir_cliente(cliente_id)

            case 9:
                # Lógica para buscar livro por título
                titulo = input("Digite o título do livro que deseja buscar: ")
                biblioteca.buscar_livro_por_titulo(titulo)
            case 10:
                print("Saindo...")
                break
            case _:
                print("Opção inválida. Por favor, digite uma opção válida.")
    except ValueError as e:
        print("Entrada inválida. Por favor, digite um número correspondente à opção desejada.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

     