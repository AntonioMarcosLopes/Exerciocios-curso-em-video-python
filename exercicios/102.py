def fatorial(fatorial, show=0):
    """
    -> o program irá fazer um fatorial de num numero
    :param fatorial: numero que sera utilitizado no fatorial
    :param show: se quer mostrar a conta ou não
    """
    f = 1
    print('-'*20)

    for c in range(fatorial, 0, -1):
        if show:
            print(c, end='')
            if c > 1:
                print(' x ', end='')
            else:
                print(' = ', end='')
        f *= c
    return f

print(fatorial(5))