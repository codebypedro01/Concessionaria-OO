from modulos.veiculo import Veiculo

class Moto(Veiculo):
    def __init__(self, marca, modelo, categoria):
        super().__init__(marca, modelo)
        self.categoria = categoria

    def __str__(self):
        return f"Marca: {self.marca}\nModelo: {self.modelo}\nSituação do Veiculo: {"Ligado" if self._ligado else "Desligado"}\nCategoria: {self.categoria}"
