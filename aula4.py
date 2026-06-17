class Loja:
    def __init__(self,nome,preço,estoque):
        self.nome= nome
        self.preço = preço
        self.estoque = estoque

    def mostrar(self):
        print(f'Nome: {self.nome}|Preço: {self.preço}|Estoque: {self.estoque}')

    def adicionarEstoque(self):
        adicionar= int(input('Digite a quantidade que deseja adicionar: '))
        self.estoque += adicionar

    def vender(self):
        venda= int(input('Digite a quantidade que será comprada: '))
        if self.estoque < venda:
            print('Voce não pode vender!')
        else:
            self.estoque -= venda
            print(f'O valor final da venda é {self.estoque}')

loja1= Loja('Eloá', 1.50, 50)
loja1.mostrar()
loja1.adicionarEstoque()
loja1.vender()