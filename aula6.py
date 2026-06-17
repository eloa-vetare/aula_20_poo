class Pessoa:
    def __init__(self,marca,modelo,bateria):
        self.modelo = modelo
        self.marca = marca
        self.bateria = bateria

    def mostrar(self):
       print(f'Modelo: {self.modelo}|Marca: {self.marca}| Bateria: {self.bateria}')

    def ligar(self):
        while self.bateria >0 and self.bateria < 100:
            print(f'Descarregando...{self.bateria}%')
            self.bateria -= 10

    def carregar(self):
       while self.bateria <10 and self.bateria>0:
        print(f'Carregando...{self.bateria}%')
        self.bateria += 10
    

pessoa1= Pessoa('Galaxy', 'Samsung', 50)
pessoa1.ligar()
pessoa1.carregar()
pessoa1.mostrar()