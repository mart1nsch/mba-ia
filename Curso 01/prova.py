itens = ['X', 'Y', 'X', 'Z', 'Y', 'X']
contagem = {}

for x in itens:
    if x in contagem:
        contagem[x] += 1
    else:
        contagem[x] = 1

frequentes = []

for chave in contagem:
    if contagem[chave] > 2:
        frequentes.append(chave)

frequentes.sort()
print(frequentes)