from modulos.veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, marca, modelo, qtd_portas):
        super().__init__(marca, modelo)
        self.qtd_portas = qtd_portas

    def __str__(self):
        return f"Marca: {self.marca}\nModelo: {self.modelo}\nSituação do Veiculo: {"Ligado" if self._ligado else "Desligado"}\nQuantidade de portas: {self.qtd_portas}"
