
class Carro:
    def __init__(self, marca, modelo, velocidade, consumo_combustivel):
        self.__marca = ""
        self.__modelo = ""
        self.__velocidade = 0
        self.__consumo_combustivel = 0.0

        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_velocidade(velocidade)
        self.set_consumo_combustivel(consumo_combustivel)

    # Getters
    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_velocidade(self):
        return self.__velocidade

    def get_consumo_combustivel(self):
        return self.__consumo_combustivel

    # Setters
    def set_marca(self, marca):
        if isinstance(marca, str) and 1 <= len(marca) < 100:
            self.__marca = marca
        else:
            print("Marca inválida!")

    def set_modelo(self, modelo):
        if isinstance(modelo, str) and 1 <= len(modelo) < 100:
            self.__modelo = modelo
        else:
            print("Modelo inválido!")

    def set_velocidade(self, velocidade):
        if velocidade >= 0:
            self.__velocidade = velocidade

            if velocidade == 0:
                print("Este veículo está parado!")
            else:
                print(f"Velocidade atual: {velocidade} km/h")
        else:
            print("Velocidade inválida!")

    def set_consumo_combustivel(self, consumo):
        if consumo >= 0:
            self.__consumo_combustivel = consumo
            print(f"Combustível no tanque: {consumo} L")
        else:
            print("Consumo inválido!")

    def exibir(self):
        print("\nMarca:", self.get_marca())
        print("Modelo:", self.get_modelo())
        print("Velocidade:", self.get_velocidade(), "km/h")
        print("Combustível:", self.get_consumo_combustivel(), "L")


class CarroAutomatico(Carro):

    def __init__(self, marca, modelo, velocidade, consumo_combustivel, marcha):
        super().__init__(marca, modelo, velocidade, consumo_combustivel)

        self.__marcha = ""
        self.set_marcha(marcha)

    def get_marcha(self):
        return self.__marcha

    def set_marcha(self, marcha):
        if marcha in ["P", "R", "N", "D"]:
            self.__marcha = marcha

            if marcha == "P":
                self.set_velocidade(0)

            elif marcha == "R":
                print("Marcha ré selecionada!")

            elif marcha == "N":
                self.set_velocidade(0)

            elif marcha == "D":
                print("Marcha de direção selecionada!")

        else:
            print("Marcha inválida!")

    def exibir(self):
        super().exibir()
        print("Marcha atual:", self.get_marcha())


# Criando um carro normal
c1 = Carro("Chevrolet", "Onix", 0, 50)

c1.exibir()

print("\n----------------------")

# Criando um carro automático
c2 = CarroAutomatico("Toyota", "Corolla", 60, 50, "D")

c2.exibir()
