print('SISTEMA DE PERGUNTAS E RESPOSTAS')
print()

perguntas = {
    'pergunta_1':
    {
        'pergunta':'Qual é a capital de angola ?',
        'respostas':{'a':'Huambo','b':'Benguela','c':'Luanda'},
        'resposta_certa':'c'
    },
    'pergunta_2':
    {
        'pergunta':'Em que ano angola se tornou independente ?',
        'respostas':{'a':'1922','b':'1975','c':'1992'},
        'resposta_certa':'b'
    }
}

print()

acertos = 0
erros = 0
for pk,pv in perguntas.items():
    print(f'{pk} : {pv['pergunta']}')

    print('Respostas : ')
    for rk,rv in pv['respostas'].items():
        print(f'[{rk}] : {rv}')
    print()
    resposta_usuario = input('Sua resposta : ')

    if resposta_usuario == pv['resposta_certa']:
        print('EHHHHH!! Voce acertou, parabens.')
        acertos+=1
    else:
        print('Ops !!! Voce errou, tente novamente.')
        erros+=1

print()
print(f'Voce acertou {acertos} perguntas e errou {erros}.')
print('Volte sempre para diversao')