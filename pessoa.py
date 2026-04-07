class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def mostrar(self):
        print(f"Nome: {self.nome}, Idade: {self.idade}")


class Aluno(Pessoa):
    def __init__(self, nome, idade, nota):
        super().__init__(nome, idade)
        self.nota = nota

    def mostrar(self):
        super().mostrar()
        print(f"Nota: {self.nota}")