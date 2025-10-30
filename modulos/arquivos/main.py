import os

caminho = input('Digite um caminho para procurar arquivos existente : ')
termo = ''

for raiz, diretorios, arquivos in os.walk(caminho):
    for arquivo in arquivos:
        # print(arquivo)
        # caminho_completo = os.path.join(raiz,arquivo)
        nome, extensao = os.path.splitext(arquivo)
        print(nome,extensao,sep=' | ')

