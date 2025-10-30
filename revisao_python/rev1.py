# Listas em python 

lista = ["Luiz","Joao","Pedro","Carlos","Noel"]

# Desempacotamento 
# nome1, nome2, nome3, nome4, nome5 = lista

for key, value in enumerate(lista):
    print(key, value)

# print(nome3)
lista_numeros = [2,34,5,6,7,12,34,56,7,88,3,44,45,678,13]
n1, n2, n3, *others = lista_numeros

print(others, n1, n2, n3)
