"""
Expressões lambda
Revisão 5
"""

produtos = [
    ['Abacaxi',250],
    ['Manga',50],
    ['Laranja',100],
    ['Pera'],30
    ]
print(produtos)
# def ordenar_por(x):
#   return x[1]
# produtos.sort()
# produtos.sort(key=lambda item:item,reverse=True)
print(sorted(produtos,key=lambda x:x[1]))

