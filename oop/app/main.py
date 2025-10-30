from escritor import Escritor,Caneta,MaquinaEscrever

escritor = Escritor('Henrique')
caneta = Caneta('Bic')
maquina = MaquinaEscrever()

escritor.ferramenta = maquina
escritor.ferramenta.escrever()

