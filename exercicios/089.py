alunos = []

quantaluno = int(input('Quantos alunos serão cadastrados? '))

for i in range(0, quantaluno):
    print(f'{i+1}º Aluno')
    nome = str(input('Nome: '))
    n1 = int(input('Nota 1: '))
    n2 = int(input('Nota 2: '))
    m = (n1 + n2)/2
    aluno = [nome, n1, n2, m]
    alunos.append(aluno[:])
    aluno.clear()


for aluno in alunos:
    print(aluno)
print(alunos)