def dobro(valor = 0, formatado=False):
    dobro = valor*2
    if formatado:
        return moeda(dobro)
    else:
        return dobro

def metade(valor = 0, formatado=False):
    metade = valor/2
    if formatado:
        return moeda(metade)
    else:
        return metade

def aumentar(valor = 0, aumento = 0, formatado=False):
    aumentado = valor*(1+(aumento/100))
    if formatado:
        return moeda(aumentado)
    else:
        return aumentado

def diminuir(valor = 0, diminuicao = 0, formatado=False):
    diminuido = valor - (valor*(diminuicao/100))
    if formatado:
        return moeda(diminuido)
    else:
        return diminuido

def moeda(preco  = 0, moeda = 'R$'):
    return f'{moeda}{preco:.2f}'.replace('.',',')

def resumo(valor = 0, aumento = 10, diminuicao = 10):
    print('-'*32)
    print(f'RESUMO DO VALOR'.center(32))
    print('-'*32)
    print(f"""Preço analisado: \t{moeda(valor)}
Dobro do preço: \t{dobro(valor, True)}
Metade do preço: \t{metade(valor, True)}
{aumento}% de aumento: \t{aumentar(valor, aumento, True)}
{diminuicao}% de redução: \t{diminuir(valor, diminuicao, True)}""")
    print('-'*32)