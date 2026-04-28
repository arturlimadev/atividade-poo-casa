class Veiculo:
    def __init__(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def calcular_imposto(self):
        return 0.10 * self.preco

class Carro(Veiculo):
    def __init__(self, modelo, ano, preco, marca):
        super().__init__(modelo, ano, preco)
        self.marca = marca

    def desconto(self):
        return 0.05 * self.preco

class Moto(Veiculo):
    def __init__(self, modelo, ano, preco, cilindrada):
        super().__init__(modelo, ano, preco)
        self.cilindrada = cilindrada

    def calcular_imposto(self):
        return 0.05 * self.preco

carro = Carro("Honda Civic", 2023, 156000.0, "Honda")
moto = Moto("Yamaha MT-07", 2022, 45000.0, 689)

print(f"Valor do tributo para o carro: R${carro.calcular_imposto():.2f}")
print(f"Total de taxas para a moto: R${moto.calcular_imposto():.2f}")