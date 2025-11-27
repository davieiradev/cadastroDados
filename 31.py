cadastro = list()
dados = list()
mai = men = 0
while True:
    dados.append(str(input('digite o nome da pessoa: ')))
    dados.append(int(input('digite o peso dela: ')))
    if len(cadastro) == 0:
        mai = men = dados[1]
    else:
        if dados[1] > mai:
            mai = dados[1]
        if dados[1] < men:
            men = dados[1]
    cadastro.append(dados[:])
    dados.clear()
    s = str(input('deseja continuar?[S/N] '))
    if s in 'Nn':
        break
print(f'as pessoas registradas foram um total de {len(cadastro)}')
print(f'o maior peso foi de {mai}Kg')
for p in cadastro:
    if p[1] == mai:
        print(f'{p[0]}')
print(f'o menor peso foi de {men}Kg')
for p in cadastro:
    if p[1] == men:
        print(f'{p[0]}')
