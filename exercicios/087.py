y = [[],[],[]]
somapar = 0
somacol3 = 0
maiorvalorlinha2 = 0

for i in range(0, 3):
    for n in range(0,3):
        v = int(input(f'Digite um valor para [{i}, {n}]: '))
        y[i].append(v)
        if v % 2 == 0:
            somapar += v
        if n == 2:
            somacol3 += v
        if i == 1 and v > maiorvalorlinha2:
            maiorvalorlinha2 = v

print('\nMatriz:')
for linha in y:
    for valor in linha:
        print(f'[{valor}]', end=' ')
    print()

print(f'\nSoma dos pares: {somapar}')
print(f'Soma da terceira coluna: {somacol3}')
print(f'Maior valor da segunda linha: {maiorvalorlinha2}')