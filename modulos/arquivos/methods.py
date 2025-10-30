# https://docs.python.org/3/library/functions.html#open
import os

with open('abc.txt','w+') as file:
    file.write('Linha de acoplamento \n')
    file.write('Outra linha de escrita do arquivo de texto.')

    file.seek(0)
    print(file.read())


os.remove('abc.txt')