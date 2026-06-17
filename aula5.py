class Aluno:
    def __init__(self,nome,nota):
        self.nome = nome
        self.nota = nota

    def mostrarNota(self):
        print(f'A nota do aluno é {self.nota}')

    def verificarAprovacao(self):
        if self.nota > 7:
            print('Aluno aprovado!')
        else:
            print('Aluno está reprovado!')

aluno1= Aluno('Eloá', 8)
aluno1.mostrarNota()
aluno1.verificarAprovacao()
