class Carro:
    def __init__(self,marca,modelo,velocidade):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = velocidade

    def apresentar(self):
        print(f'A marca do carro é {self.marca}|seu modelo é o {self.modelo}|sua velocidade é {self.velocidade}')

    def acelerar(self):
        self.velocidade += 10
        print(f'A velocidade atual é de {self.velocidade} ')

    def frear(self):
        self.velocidade = 0
        print(f'A velocidade atual é de {self.velocidade}')

carro1= Carro('Chevrolet','Impala', 50)
carro1.apresentar()
carro1.acelerar()
carro1.frear()