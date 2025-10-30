# classe Pessoa 

class Pessoa:
    ano_atual = 2019

    def __init__(self,nome,idade,endereco,comendo=False):
       #print(self)
       self.nome = nome
       self.idade = idade
       self.endereco = endereco

    @classmethod
    def falar(cls,palavra):
        print(f'O {cls.ano_atual} falou {palavra}')
        print(cls.ano_atual)
       # print(cls)

    def get_ano_nascimento(self):
        ano_nascimento = self.ano_atual - self.idade
        print(f'Ano de nascimento : {ano_nascimento}')
