# List Comprehension 

l1 = [1,2,3,34,5,69,7,8,1,2]
l1.sort()
# print(l1)

pares = set([x for x in l1 if x%2==0])
sorted(pares)
# print(pares)

dim = [5,7,9]
cord = [(x,y) for x in dim for y in range(3)]
print(cord)

registro = (
    ('nome','Henrique'),
    ('sobrenome','Ventura'),
    ('idade',27),
    ('Genero','Masculino')
)

# print(registro)
registro = dict(registro)

print(registro)