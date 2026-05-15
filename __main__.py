from modulos.carro import Carro
from modulos.moto import Moto

def main():
    carro1 = Carro("Porsche", "911 Turbo S", 2)
    carro2 = Carro("Ferrari", "F40", 2)
    carro3 = Carro("Fiat", "Gol", 4)

    moto1 = Moto("Harley Davidson", "Fat Boy", "Custom")
    moto2 = Moto("Kawasaki", "Ninja", "Esportiva")
    moto3 = Moto("Honda", "Biz", "CUB")

    print(carro1)
    print("-" * 20)
    print(carro2)
    print("-" * 20)
    print(carro3)
    print("-" * 20)
    print(moto1)
    print("-" * 20)
    print(moto2)
    print("-" * 20)
    print(moto3)
    print("-" * 20)

if __name__ == "__main__":
    main()