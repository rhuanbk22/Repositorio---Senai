class aluno:
    def __init__(self, idade, peso_kg, mensalidade):
        self.idadde = idade
        self.peso_kg = peso_kg
        self.mensalidade = mensalidade

    def set_nome(self,nome):
        if len(nome) >= 3 and len(nome) <= 50:
            self.__nome = nome
