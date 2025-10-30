import json

with open('funcionarios.json','r') as file:
    valor = file.read()
    valor = json.loads(valor)

for k,v in valor.items():
    print(k)
    for k1,v1 in v.items():
        print(k1,v1)