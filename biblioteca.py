import time

class Biblioteca:
    """Classe que representa uma biblioteca genérica."""
    def __init__(self):
        """Método construtor para criar um objeto da classe Biblioteca"""
        self.nome = "Biblioteca Genérica"
        self.data_fundacao = "25/03/2026"
        self.clientes = []
        self.livros = []

    def adicionar_cliente(self, cliente):
        """Adiciona um cliente à lista de clientes da biblioteca."""
        if cliente.id in [c.id for c in self.clientes]:
            print("Este cliente já está registrado na biblioteca.")
        else:
            self.clientes.append(cliente)
            print(f"Cliente '{cliente.nome}' adicionado à biblioteca.")

    def adicionar_livro(self, livro):
        """Adiciona um livro à lista de livros da biblioteca."""
        if any(l.isbn == livro.isbn for l in self.livros):
            print("Este livro já está registrado na biblioteca.")
        else:
            self.livros.append(livro)
            print(f"Livro '{livro.titulo}' adicionado à biblioteca.")

    def listar_clientes(self):
        """Lista todos os clientes registrados na biblioteca."""
        if not self.clientes:
            print("Nenhum cliente registrado na biblioteca.")
        else:
            print("Clientes registrados na biblioteca:")
            for cliente in self.clientes:
                print(f"{cliente.id} - {cliente.nome} {cliente.idade} anos, CPF: {cliente.cpf}, Email: {cliente.email}, Telefone: {cliente.telefone}")

    def listar_livros(self):
        """Lista todos os livros disponíveis na biblioteca."""
        if not self.livros:
            print("Nenhum livro registrado na biblioteca.")
        else:
            print("Livros disponíveis na biblioteca:")
            for livro in self.livros:
                disponibilidade = "Disponível" if livro.disponivel else "Indisponível"
                print(f"{livro.id} - {livro.titulo} por {livro.autor} ({livro.ano_publicacao}) - ISBN: {livro.isbn}, Editora: {livro.editora}, Páginas: {livro.numero_paginas} - {disponibilidade}")

    def emprestar_livro(self, livro_id, cliente_id):
        if livro_id not in [l.id for l in self.livros]:
            print("Livro não encontrado na biblioteca.")
            return

        if cliente_id not in [c.id for c in self.clientes]:
            print("Cliente não encontrado na biblioteca.")
            return
        
        livro = next((l for l in self.livros if l.id == livro_id), None)
        cliente = next((c for c in self.clientes if c.id == cliente_id), None)

        if livro and cliente:
            if livro.disponivel:
                livro.disponivel = False
                livro.emprestado_para = cliente
                livro.data_emprestimo = time.strftime("%d/%m/%Y")
                print(f"Livro '{livro.titulo}' emprestado para {cliente.nome} em {livro.data_emprestimo}.")
            else:
                print(f"Desculpe, o livro '{livro.titulo}' já está emprestado para {livro.emprestado_para.nome}.")

    def devolver_livro(self, livro_id):
        if livro_id not in [l.id for l in self.livros]:
            print("Livro não encontrado na biblioteca.")
            return
        
        livro = next((l for l in self.livros if l.id == livro_id), None)

        if livro:
            if not livro.disponivel:
                cliente = livro.emprestado_para
                livro.disponivel = True
                livro.emprestado_para = None
                livro.data_emprestimo = None
                print(f"Livro '{livro.titulo}' devolvido por {cliente.nome}.")
            else:
                print(f"O livro '{livro.titulo}' já está disponível na biblioteca.")

    def excluir_livro(self, livro_id):
        if livro_id not in [l.id for l in self.livros]:
            print("Livro não encontrado na biblioteca.")
            return
        
        livro = next((l for l in self.livros if l.id == livro_id), None)

        if livro:
            if livro.disponivel:
                self.livros.remove(livro)
                print(f"Livro '{livro.titulo}' excluído da biblioteca.")
            else:
                print(f"Não é possível excluir o livro '{livro.titulo}' porque ele está emprestado para {livro.emprestado_para.nome}.")

    def excluir_cliente(self, cliente_id):
        if cliente_id not in [c.id for c in self.clientes]:
            print("Cliente não encontrado na biblioteca.")
            return
        
        cliente = next((c for c in self.clientes if c.id == cliente_id), None)

        if cliente:
            livros_emprestados = [l for l in self.livros if l.emprestado_para and l.emprestado_para.id == cliente.id]
            if livros_emprestados:
                print(f"Não é possível excluir o cliente '{cliente.nome}' porque ele tem livros emprestados:")
                for livro in livros_emprestados:
                    print(f"- {livro.titulo} (emprestado em {livro.data_emprestimo})")
            else:
                self.clientes.remove(cliente)
                print(f"Cliente '{cliente.nome}' excluído da biblioteca.")

    def buscar_livro_por_titulo(self, titulo):
        """Busca um livro pelo título e retorna suas informações."""
        livros_encontrados = [livro for livro in self.livros if titulo.lower() in livro.titulo.lower()]
        if livros_encontrados:
            print(f"Livros encontrados com o título '{titulo}':")
            for livro in livros_encontrados:
                disponibilidade = "Disponível" if livro.disponivel else "Indisponível"
                print(f"{livro.id} - {livro.titulo} por {livro.autor} ({livro.ano_publicacao}) - ISBN: {livro.isbn}, Editora: {livro.editora}, Páginas: {livro.numero_paginas} - {disponibilidade}")
        else:
            print(f"Nenhum livro encontrado com o título '{titulo}'.")