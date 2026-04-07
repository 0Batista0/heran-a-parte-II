class CCorrente:
    def __init__(self, numero, saldo, cliente):
        self.numero = numero
        self.saldo = saldo
        self.cliente = cliente

    def creditar(self, valor):
        self.saldo += valor

    def debitar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente")

    def getSaldo(self):
        return self.saldo


class CEspecial(CCorrente):
    def __init__(self, numero, saldo, cliente, limite):
        super().__init__(numero, saldo, cliente)
        self.limite = limite

    def debitar(self, valor):
        if valor <= (self.saldo + self.limite):
            self.saldo -= valor
        else:
            print("Limite insuficiente")


class CPoupanca(CCorrente):
    def __init__(self, numero, saldo, cliente, saldoMinimo):
        super().__init__(numero, saldo, cliente)
        self.saldoMinimo = saldoMinimo

    def debitar(self, valor):
        if (self.saldo - valor) >= self.saldoMinimo:
            self.saldo -= valor
        else:
            print("Não pode ficar abaixo do saldo mínimo")

    def atualizarSaldo(self):
        self.saldo *= 1.02  # exemplo: rendimento de 2%

    def getSaldoMinimo(self):
        return self.saldoMinimo


class CInvestimento(CCorrente):
    def __init__(self, numero, saldo, cliente, dataInvestimento, periodo):
        super().__init__(numero, saldo, cliente)
        self.dataInvestimento = dataInvestimento
        self.periodo = periodo

    def atualizarSaldo(self):
        self.saldo *= 1.05  # exemplo: rendimento de 5%

conta = CEspecial(1, 1000, "Felipe", 500)
conta.debitar(1200)
print(conta.getSaldo())