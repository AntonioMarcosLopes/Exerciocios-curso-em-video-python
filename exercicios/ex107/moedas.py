def dobro(valor):
    dobro = valor*2
    return f'{dobro:.2f}'

def metade(valor):
    metade = valor/2
    return f'{metade:.2f}'

def aumentar(valor, aumento):
    aumentado = valor*(1+(aumento/100))
    return f'{aumentado:.2f}'

def diminuir(valor, diminuicao):
    diminuido = valor - (valor*(diminuicao/100))
    return f'{diminuido:.2f}'