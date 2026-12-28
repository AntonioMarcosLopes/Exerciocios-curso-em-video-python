from random import randint

lista = list()

def sorteia(intervalo):
    for i in range(0, 5):
        i = randint(0, intervalo)
        lista.append(i)
    print(lista)

def somaPar(valores):
    soma = 0
    for v in valores:
        if v % 2 == 0:
            soma += v
    print(soma)


sorteia(5)
somaPar(lista)