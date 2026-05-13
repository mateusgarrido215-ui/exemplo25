op = 999
adm =[]
usuario = []
rebanho = ['vaca']

while op != 0:
    print('------MENU------')
    print('1- loguim adm')
    print('2- loguim usuario')
    print('3- sair')
    op = int(input('digite uma opacao: '))

    if op == 1:
        usuario = input('digite seu nome de usuario: ')
        senha = input('digite sua senha: ')
        loguim = ([usuario, senha])
        proximo = input('o que voce quer fazer agora (cadastrar, buscar, atualizar ou remover). ').lower()

        if proximo == 'cadastrar':
            cadastrar = input('qual animal voce vai cadastrar? ')
            rebanho.insert(cadastrar)
            print(rebanho)
        elif proximo == 'buscar':
            print(rebanho)
            buscar = input('qual animal/produto voce esta procurando? ')
            
            for i in range(len(rebanho)):
                if buscar == rebanho[i]:
                    index = i
                    break
            if index >= 0:
                rebanho[index]
                print(rebanho)
        elif proximo == 'atualizar':
            index = -1
            print(rebanho)
            buscar = input('informe o animal que voce esta buscando  ')
            for i in range(len(rebanho)):
                if buscar == rebanho[i]:
                    index = i
                    break

            if index >= 0:
                novo_valor = input('qual o animal que voce deseja atualizar')
                rebanho[index] = novo_valor
                print(rebanho)
            else:
                print('animal nao encontrado')
    elif op == 2:
        usuario = input('digite seu nome de usuario: ')
        senha = input('digite sua senha: ')
        loguim = ([usuario, senha])
    
    elif op == 3:
        print('menu encerrado')
        break