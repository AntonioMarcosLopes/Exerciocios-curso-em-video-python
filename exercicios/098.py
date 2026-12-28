from time import sleep

def contador(init, fim, step):    
    print(f'Com inicio em {init} ate {fim} em {step} de {step}')

    if init < fim:
        cont = init
        while cont < fim:
            print(cont, end=', ')
            cont += step
            sleep(0.5)
        print()
    else:
        cont = init
        while cont > fim:
            print(cont, end=', ')
            cont += step
            sleep(0.5)
        print()

contador(1, 10, 1)

contador(10, 0, -2)

contador(0, 12, 2)