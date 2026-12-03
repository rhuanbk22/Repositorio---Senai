from datetime import date

class ProdutoPerecivel(produto):

    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self._data_validade = data_validade

    def get_data_validade(self):
        return self._data_validade

    def set_data_validade(self, data):
        if isinstance(data, date):
            self._data_validade = data
        else:
            print("A data deve ser um objeto date(ano, mês, dia)")

    def esta_vencido(self):
        return date.today() > self._data_validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self._data_validade}")

        status = "Vencido" if self.esta_vencido() else "No prazo"
        print(f"Status: {status}")


pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026, 10, 20))

pp1.exibir()