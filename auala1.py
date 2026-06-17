class Pessoa:
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade =idade


    def apresentar(self):
        print(f'Olá, meu nome é {self.nome} | idade: {self.idade}')
      
    def fazerAniversario(self):
        self.idade += 1

    def verificarIdade(self):
        if self.idade <18:
            print('Menor de idade')
        else:
            print('Maior de idade')
            
pessoa1= Pessoa('Eloá', 16)
pessoa1.apresentar()
pessoa1.fazerAniversario()
pessoa1.apresentar()
pessoa1.verificarIdade()

pessoa2 = Pessoa('Rafael', 16)
pessoa2.apresentar()
pessoa2.fazerAniversario()
pessoa2.apresentar()
pessoa2.verificarIdade()