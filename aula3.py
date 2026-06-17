class Conta:
    def __init__(self,titular,saldo):
        self.titular= titular
        self.saldo= saldo

    def apresentar(self):
        print(f'Titular: {self.titular}| saldo: {self.saldo}')

    def depositar(self):
        deposito= int(input('Insira o valor que deseja depositar: '))
        self.saldo += deposito
        print(f'Deposito total: {self.saldo}')

    def sacar(self):
        retirar= int(input('Digite o valor que deseja sacar: '))
        if retirar > self.saldo:
            print('Você não pode sacar esse valor!')
        else:
            print('Saque realizado com sucesso')


conta1= Conta('Eloá', 50)
conta1.apresentar()
conta1.depositar()
conta1.sacar()