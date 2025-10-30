# Modulo de calculo de porcentagem 
from vendas.formata import preco

def aumento(valor,porcentagem,formatar=False):
    r = valor + (valor * porcentagem / 100)
    if formatar:
        return preco.real(r)
    return r

def reducao(valor,porcentagem,formatar=False):
    r = valor - (valor * porcentagem / 100)
    if formatar:
        return preco.real(r)
    return r
