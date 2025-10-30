"""
Criando um sistema de cadastramento com python
"""

def identicar(bilhete,nome=None,idade=None,altura=None):
    print(f'Nº do bilhete : {bilhete}')
    print(f'Nome Completo : {nome}')
    print(f'Idade aproximada : {idade}')
    print(f'Mede {altura}m de altura.')
    print('...')
    print('Processamento dos dados concluido com exito.')

identicar('006364345LA048','Henrique Ernesto Avindo Ventura',25,1.79)