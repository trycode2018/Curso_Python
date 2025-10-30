import os
import shutil

caminho = r'C:\xampp\htdocs\modulos\arquivos\doc'
novo_caminho = r'C:\xampp\htdocs\modulos\arquivos\new_docs'

try:
    os.mkdir(novo_caminho)
except FileExistsError as e:
    #print(f'Pasta {novo_caminho} ja existe.')
    pass


for root,dirs,files in os.walk(caminho):
    for file in files :
        old_file_path = os.path.join(root,file)
        new_file_path = os.path.join(novo_caminho,file)
        # print(old_file_path)

        shutil.move(old_file_path,new_file_path)
        print(f'Arquivo {file} movido com sucesso!')