# Classe base
class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base


# Subclasse Gerente
class Gerente(Funcionario):
    def calcular_salario(self):
        return self.salario_base * 1.20


# Subclasse Estagiario
class Estagiario(Funcionario):
    def calcular_salario(self):
        return self.salario_base


# Criando os funcionários
gerente1 = Gerente("Carlos", 3000)
estagiario1 = Estagiario("Pedro", 1500)


# Exibindo os salários
print("Funcionário:", gerente1.nome)
print("Salário do gerente: R$", gerente1.calcular_salario())

print("----------------------")

print("Funcionário:", estagiario1.nome)
print("Salário do estagiário: R$", estagiario1.calcular_salario())