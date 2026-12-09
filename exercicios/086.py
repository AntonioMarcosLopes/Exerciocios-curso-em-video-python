y1 = [[],[],[]]
y2 = [[],[],[]]
y3 = [[],[],[]]

for i in range(0, 3):
    v = int(input(f'Digite um valor para [{i}, 0]: '))
    y1[i].insert(0,v)
for i in range(0, 3):
    v = int(input(f'Digite um valor para [{i}, 1]: '))
    y2[i].insert(0,v)
for i in range(0, 3):
    v = int(input(f'Digite um valor para [{i}, 2]: '))
    y3[i].insert(0,v)

print(f"""{'=-'*30}
{y1}
{y2}
{y3}""")