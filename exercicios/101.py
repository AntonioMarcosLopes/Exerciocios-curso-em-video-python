

def votar(nascimento = 0):
    """
    -> diga a data de nascimento que sera mostrado sua situação de voto
    :param nascimento: cvalor da data de nascimento
    o codigo transformaras em idade com base no ano atual e irá checar a situação de voto
    """
    from datetime import date

    ano = date.today().year
    idade = ano - nascimento

    if idade <= 0:
        return f'{idade} é valor invalido'
    elif idade < 16:
        return f'Com {idade} anos é proibido votar'
    elif idade < 18 or idade > 70:
        return f'Com {idade} anos voto é opcional'
    else:
        return f'Com {idade} anos seu voto é obrigatorio'

nasc = int(input("Digite seu ano de nascimento: "))
resp = votar(nasc)
print(f'{resp}')