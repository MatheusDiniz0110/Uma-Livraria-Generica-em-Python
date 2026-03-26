

class Livro:
    """Classe que representa um livro em uma biblioteca."""
    contador = 1

    def __init__(self, titulo, autor, ano_publicacao, isbn, editora, numero_paginas):
        """Método construtor para criar um objeto da classe Livro"""
        self.id = Livro.contador
        Livro.contador += 1
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.isbn = isbn
        self.editora = editora
        self.numero_paginas = numero_paginas
        self.disponivel = True  # Indica se o livro está disponível para empréstimo
        self.emprestado_para = None  # Armazena o nome da pessoa que pegou o livro emprestado, se aplicável
        self.data_emprestimo = None  # Armazena a data do empréstimo, se aplicável

    def __str__(self):
        return f"{self.id} - '{self.titulo}' por {self.autor} ({self.ano_publicacao}) - ISBN: {self.isbn}, Editora: {self.editora}, Páginas: {self.numero_paginas}"