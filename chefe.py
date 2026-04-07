class Empregado:
    def __init__(self, codigo, nome, email, salario):
        self.codigo = codigo
        self.nome = nome
        self.email = email
        self.salario = salario

    def getSalario(self):
        return self.salario

    def aumentoSalario(self, percentual):
        self.salario += self.salario * percentual


class Chefe(Empregado):
    def __init__(self, codigo, nome, email, salario, beneficio):
        super().__init__(codigo, nome, email, salario)
        self.beneficio = beneficio

    def aumentoSalario(self, percentual):
        self.salario += (self.salario * percentual) + self.beneficio


class Estagiario(Empregado):
    def __init__(self, codigo, nome, email, salario, desconto):
        super().__init__(codigo, nome, email, salario)
        self.desconto = desconto

    def aumentoSalario(self, percentual):
        self.salario += (self.salario * percentual) - self.desconto