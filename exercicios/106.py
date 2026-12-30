from shutil import get_terminal_size
from time import sleep

c = ['\033[m','\033[0;37;41m', '\033[0;37;42m', '\033[0;37;43m', '\033[0;37;44m', '\033[0;37;45m', '\033[0;30;47m']
#0 - sem cores
#1 - veremelho
#2 - verde
#3 - amarelo
#4 - azul
#5 - roxo
#6 - branco

def ajuda(com):
    titulo(f'A cessando o manual do comandop \'{com}\'', 4)
    sleep(1)
    print(c[3], end='')
    help(com)
    print(c[0], end='')
    sleep(1)

def titulo(msg, cor=0):
    largura = get_terminal_size().columns
    borda = '-' * largura
    texto = f'  {msg}'[:largura].ljust(largura)

    for linha in (borda, texto, borda):
        print(f'{c[cor]}{linha}{c[0]}')

comando = ''
while True:
    titulo('SISTEMA DE AJUDA PY HELP', 2)
    comando = str(input('Função ou bibloteca> '))
    if comando.upper() == 'FIM':
        break
    else: 
        ajuda(comando)
titulo('ATÉ LOGO!', 1)
