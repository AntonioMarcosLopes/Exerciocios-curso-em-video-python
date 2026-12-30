def ficha(nome=0, gols=0):
    if nome:
        if gols:
            return f"O jogador {nome} fez {gols} gol(s) no campeonato"
        else:
            return f'O jogador {nome} fez 0 gol(s) no campeonato'
    else:
        if gols:
            return f'O jogador <desconhecido> fez {gols} gol(s) no campeonato'
        else:
            return 'O jogador <desconhecido> fez 0 gol(s) no campeonato'
    
n = str(input('Nome do jogador: '))
g = str(input('Número de gols: '))
print(ficha(n, g))