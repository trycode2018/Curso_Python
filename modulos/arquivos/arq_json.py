import json

funcionarios = {
    'professor':{
        'nome':'Henrique Ventura',
        'idade':26,
        'telefone':'(+244)927476913',
        'email':'henriqueventura2022@gmail.com',
        'especialidade':'Desenvolvimento de Software'
    },
    'coordenador':{
        'nome':'Helder Daniel',
        'idade':42,
        'telefone':'(+244)923804381',
        'email':'helderdaniel@hotmail.com',
        'especialidade':'Recursos Humanos'
    }
}

func_json = json.dumps(funcionarios,indent=True)
with open('funcionarios.json','w+') as file:
    file.write(func_json)



