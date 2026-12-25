estastiscas_jogador = dict()
gols = list()


nome = str(input('Nome do jogador: '))
partidas = int(input(f'Quantas partidas {nome} jogou? '))

for i in range(0, partidas):
    gols_partida = int(input(f'Quantos gols na partida {i+1}? '))
    gols.append(gols_partida)

totalgols = sum(gols)

estastiscas_jogador['nome'] = nome
estastiscas_jogador['gols'] = gols
estastiscas_jogador['total'] = totalgols

print('-='*30)

print(estastiscas_jogador)

print('-='*30)

for i, v in estastiscas_jogador.items():
    print(f'O campo {i} tem o valor {v}')

print('-='*30)

for i, v in enumerate(gols):
    print(f'Na partida {i+1}, fez {v} gols')