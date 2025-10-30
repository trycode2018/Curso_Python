tupla = (7,80,91,23,7,45,45)
print(tupla)

indice = tupla.index(80)
print(indice)
print(tupla.count(7))

clientes = {
    'cliente_1':{'nome':'Henrique','sobrenome':'Ventura'},
    'cliente_2':{'nome':'Carlos','sobrenome':'Moma'},
    'cliente_3':{'nome':'Abel','sobrenome':'Seke'}
}
for cliente_k,cliente_v in clientes.items():
    print(f'Exibindo o cliente {cliente_k}')
    for key,value in cliente_v.items():
        print(f'{key} {value}')

print(clientes.items())
print(clientes.get('cliente_3').get('nome'))

