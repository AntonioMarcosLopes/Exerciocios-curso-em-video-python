def dobro(valor = 0):
    dobro = valor*2
    return dobro

def metade(valor = 0):
    metade = valor/2
    return metade

def aumentar(valor = 0, aumento = 0):
    aumentado = valor*(1+(aumento/100))
    return aumentado

def diminuir(valor = 0, diminuicao = 0):
    diminuido = valor - (valor*(diminuicao/100))
    return diminuido

def moeda(preco  = 0, moeda = 'R$'):
    return f'{moeda}{preco:.2f}'.replace('.',',')