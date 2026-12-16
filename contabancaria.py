
class Conta:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Deposito realizado!")
        else:
            print("Valor invalido!")

    def sacar(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
            print("Saque realizado!")
        else:
            print("Saldo insuficiente!")

    def get_saldo(self):
        return self.__saldo

    def get_titular(self):
        return self.__titular

    def alterar_saldo(self, valor):
        self.__saldo = valor

    def extrato(self):
        print("Titular:", self.__titular)
        print("Saldo: R$", self.__saldo)


class ContaCorrente(Conta):
    def __init__(self, titular, saldo, limite):
        super().__init__(titular, saldo)
        self.__limite = limite

    def sacar(self, valor):
        if valor > 0 and valor <= self.get_saldo() + self.__limite:
            novo_saldo = self.get_saldo() - valor
            self.alterar_saldo(novo_saldo)
            print("Saque realizado!")
        else:
            print("Limite insuficiente!")

    def extrato(self):
        super().extrato()
        print("Limite:", self.__limite)


class ContaPoupanca(Conta):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.__taxa_rendimento = taxa_rendimento

    def render(self):
        rendimento = self.get_saldo() * self.__taxa_rendimento / 100
        novo_saldo = self.get_saldo() + rendimento
        self.alterar_saldo(novo_saldo)
        print("Rendimento aplicado!")

    def extrato(self):
        super().extrato()
        print("Taxa de rendimento:", self.__taxa_rendimento, "%")



conta1 = ContaCorrente("Joao", 1000, 500)
conta2 = ContaPoupanca("Maria", 2000, 2)


print("\nCONTA CORRENTE")
conta1.depositar(200)
conta1.sacar(1500)
conta1.extrato()


print("\nCONTA POUPANCA")
conta2.depositar(300)
conta2.render()
conta2.extrato()
