from abc import ABC , abstractmethod

class Autenticavel(ABC):

    @abstractmethod
    def autenticar(self,email,senha):
        pass

class Usuario(Autenticavel):
    def __init__(self,email,senha):
        super().__init__()
        self.email = email
        self.senha = senha
        
    def autenticar(self, email, senha):
        return self.email == email and self.senha==senha

u1 = Usuario('henriqueventura22@gmail.com','henrique123@')
print(u1.autenticar('henriqueventura22@gmail.com','henrique123@'))

