def maior(*valores):
    print('Os valores são: ', end='')
    maior = 0
    for num in valores:
        print(num, end=' ')
        if num > maior:
            maior = num
    print()
    print(f'{maior} é o maior valor entre os números')

maior(1, 2, 3, 4, 5, 6)

maior(25, 2, 3, 50, 34, 1)
