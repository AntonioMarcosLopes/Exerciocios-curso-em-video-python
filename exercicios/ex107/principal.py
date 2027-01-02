import moedas
from time import sleep

valor = float(input('Digite o valor desejado R$'))
print(f"Paro o valor R${valor:.2f} temos que")
sleep(0.5)
print(f'O seu dobro é R${moedas.dobro(valor)}')
print(f'Com aumento de 10% fica {moedas.aumentar(valor, 10)}')
print(f'Com diminuicao de 10% fica {moedas.diminuir(valor, 10)}')
print(f'O seu dobro é R${moedas.metade(valor)}')