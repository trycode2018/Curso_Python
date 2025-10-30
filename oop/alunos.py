turmas = {
    't112ct':{'n_alunos':15,'sala':18},
    'tg12ct':{'n_alunos':23,'sala':19}
}

for k,v in turmas.items():
    print(f'Turma {k}')
    for x,y in v.items():
        print(x,y)