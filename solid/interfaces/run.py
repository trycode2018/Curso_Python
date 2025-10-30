from abc import ABC, abstractmethod

class crud:
    @abstractmethod
    def inserir(self,nome,email):
        pass

class Pessoa(crud):
    def __init__(self,nome,email):
        super().__init__()
        self.nome = nome
        self.email = email

    def inserir(self, nome, email):
        print(f'Cadastro de : {nome} - {email}')

p1 = Pessoa('Sara Ventura','sara123@gmail.com')
p1.inserir('Antonio de Carvalho','antonio34@hotmail.com')

