print(10*'-=','Caadastro de funcionário',10*'-=')

funcionaio = dict()

nome = str(input("Nome: "))
nasc = int(input('Anos de nascimento: '))
ctps = int(input('Carteira de Trabalho (0 é que não tem)'))

funcionaio['nome'] = nome
funcionaio['nascimento'] = nasc


if ctps != 0:
    funcionaio['ctps'] = ctps
    funcionaio['contratação'] = int(input('Ano de contratação: '))
    funcionaio['salário'] = int(input('Salário: R$'))
else: 
    funcionaio['ctps'] = ctps

print('-='*30)
for i, v in funcionaio.items():
    print(f'{i} tem o valor {v}')