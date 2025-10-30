class Usuario:
    def __init__(self,nome: str,email: str,senha: str):
        self.nome= nome
        self.email = email
        self.senha = senha
    
    def cadastrar(self,nome,email,senha):
        if self.__validate_user:
            self.__register_user(nome,email,senha)
    
    def __validate_user(self,email,senha):
        return isinstance(email,str) and len(senha)>3
    
    def __register_user(self,nome,email,senha: str):
        print('Acessando o banco de dados...')
        print(f'Cadastrando {nome} com email : {email} e senha restrita : {senha.encode()}.')

henrique = Usuario('Henrique Ventura','henrique@gmail.com','123hv54')
henrique.cadastrar('Manuel Terra','manu@gmail.com','009fg!')