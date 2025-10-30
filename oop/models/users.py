class User:
    def __init__(self,nome,email,senha):
        self._nome = nome
        self.email = email
        self.senha = senha
    
   # @property
   # def nome(self):
    #    return self._nome


u1 = User('Henrique','henrique@gmail.com','1234')
print(u1._nome)
