class Pessoa:
    """Classe que representa uma pessoa com atributos como nome, idade, cpf, ano de nascimento, email e telefone para poder emprestar livros em uma biblioteca."""
    contador = 1
    def __init__(self, nome, idade, cpf, ano_nascimento, email, telefone):
        """Método construtor para criar um objeto da classe Pessoa"""
        self.id = Pessoa.contador
        Pessoa.contador += 1
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.ano_nascimento = ano_nascimento
        self.email = email
        self.telefone = telefone

    def __str__(self):
        return f"{self.id} - {self.nome} ({self.idade} anos) - CPF: {self.cpf}, Email: {self.email}, Telefone: {self.telefone}"
