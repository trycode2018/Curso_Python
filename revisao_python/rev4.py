"""
Funções (def) em python - *args e **kwargs
Revisão 4 
"""

def func(*args,**kwargs):
    print(args)
    print(kwargs)
    # kwargs['idade'] = 25
    idade = kwargs.get('idade') 
    if idade is not None:
        print(idade)
    else:
        print('Erro ao buscar a idade...')

numeros = [10,22,34,12,7]
lista = [1,2,34]
pessoa = {'nome':'Henrique','sobrenome':'Ventura','idade':25}

func(numeros,lista,nome='Henrique',sobrenome='Ventura',idade=28)

