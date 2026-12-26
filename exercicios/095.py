estastiscas_jogador = dict()
gols = list()
jogadores = list()

while True:
    estastiscas_jogador.clear()
    gols.clear()

    nome = str(input('Nome do jogador: '))
    partidas = int(input(f'Quantas partidas {nome} jogou? '))

    for i in range(0, partidas):
        gols_partida = int(input(f'Quantos gols na partida {i+1}? '))
        gols.append(gols_partida)

    totalgols = sum(gols)

    estastiscas_jogador['nome'] = nome
    estastiscas_jogador['gols'] = gols
    estastiscas_jogador['total'] = totalgols

    jogadores.append(estastiscas_jogador.copy())

    while True:
        resp = str(input('Quer continuar? [S/N] ')).upper()[0]
        if resp in 'SN':
            break
        print('ERRO!! apenas é valido responder coom S ou N')
    if resp == 'N':
        break
print('-='*30)
print('cod ', end  = '')

for i in estastiscas_jogador.keys():
    print(f'{i:<15}', end = '')
print()
print('-'*43)
for i, j in enumerate(jogadores):
    print(f'{i:>3} ', end = '')
    for d in j.values():
        print(f'{ str(d):<15}', end = '')
    print()
print('-'*43)
print('-='*30)
while True:
    busca = int(input('Digite o cod do jogador que deseja saber as estasticas (999) para encerrar: '))
    if busca == 999:
        break
    if busca >= len(jogadores):
        print('Valor não existente, tente novamente')
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {jogadores[busca]['nome']}')
        for i, v in enumerate(jogadores[busca]['gols']):
            print(f'Na partida {i+1}, fez {v} gols')


