aluno_nota = {}

print('-='*15,f'1º Aluno', '-='*15)
nome = str(input('Nome do aluno: '))
n1 = int(input('Nota 1: '))
n2 = int(input('Nota 2: '))

m = (n1 + n2)/2

if m > 7:
    aluno_nota['Situação'] = 'Situação é aprovado'
elif m > 5:
    aluno_nota['Situação'] = 'Situação é recuperação'
else:
    aluno_nota['Situação'] = 'Situação é reprovado'

aluno_nota['nome'] = nome
aluno_nota['média'] = m

print('-='*10)

print(f"""Nome é igual a {aluno_nota['nome']}
Média é igual a {aluno_nota['média']}
{aluno_nota['Situação']}""")
    