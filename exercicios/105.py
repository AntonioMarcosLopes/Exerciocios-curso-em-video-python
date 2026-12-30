def notas(*notas, sit=0):
    """
    -> adiciona qualquer quantidade de notas e falara total de notas, maior, menor, média
    :param notas: coloque quais são as notas
    :param sit: diga se uqer ver a situaçõa ou não
    :return: retorna o dicionario com as informações sobre os alunos  
    """
    r = dict()
    r['total'] = len(notas)
    r['maior'] = max(notas)
    r['menor'] = min(notas)
    r['média'] = sum(notas)/len(notas)
    if sit:
        if r['média'] >= 7:
            r['situação'] = 'BOA'
        elif r['média'] >= 5:
            r['situação'] = 'RAZOÁVEL'
        else:
            r['situação'] = 'RUI'
    return r

help(notas)

resp = notas(5.5, 2.5, 9, 8.5, sit=True)    
print(resp)