import moedas
from time import sleep

valor = float(input('Digite o valor desejado R$'))
print(f"Paro o valor {moedas.moeda(valor)} temos que")
sleep(0.5)
print(f'O seu dobro é {moedas.dobro(valor, formatado=True)}')
print(f'Com aumento de 10% fica {moedas.aumentar(valor, 10,formatado=True)}')
print(f'Com diminuicao de 10% fica {moedas.diminuir(valor, 10)}')
print(f'O seu dobro é {moedas.metade(valor)}')