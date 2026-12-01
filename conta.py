class contaBancaria:
    def __init__(self, titular, saldo_inicial):
        self._titular = titular
        self._saldo = 0.0
        self.set_saldo(saldo_inicial) # lá usa o setter1

    # ---getter---

    def get_saldo(self):
        return self._saldo

    def get_titular(self):
        return self._titular

    # --- setter com validação ---
    def set_saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else:
            print(" Saldo não pode ser negativo. Operação ignorada.")

# testando
conta = contaBancaria("Raul", 500.0)
conta.set_saldo(-100)    # Saldo não pode ser negativo
print(conta.get_saldo()) # 500.0 - valor original preservado     