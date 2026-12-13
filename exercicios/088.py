palpites= []
palpite = []
cont = 0

from random import randint

print('-='*20, 'PALPITES MEGA-SENA','-='*20)
palpitequant = int(input('Quantos jogos serão feitos? '))

# for i  in range(0, palpitequant):
#     palpite = [randint(1, 61), randint(1, 61), randint(1, 61), randint(1, 61), randint(1, 61), randint(1, 61)]
#     palpites.append(palpite[:])
#     palpite.clear()
for i in range(0, palpitequant):
    while True: 
        num = randint(1, 60)
        if num not in palpite:
            palpite.append(num)
            cont += 1
        if cont >= 6:
            break
    cont = 0
    palpites.append(palpite[:])
    palpite.clear()

print(f'Esses são os {palpitequant} palpíte(s):\n {palpites}')