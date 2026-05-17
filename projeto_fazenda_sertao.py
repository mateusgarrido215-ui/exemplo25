op = 999
adm =['admin', '123', 'ADM']
usuario = ['cliente', '456', 'CLIENTE']
rebanho = ['suino']
produtos = []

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
        print('bem-vindo ADM')
        proximo = input('o que voce quer fazer agora?\n1-cadastrar\n2-buscar\n3-atualizar\n4-remover\n').lower()

        if proximo == 'cadastrar':

            tipo = input('tipo de animal: ')
            identificacao = input('identificacao: ')
            statos = input('statos do animal: ')

            animal = [tipo, identificacao, statos]
            rebanho.append(animal)

            print('animal cadastrado', rebanho)

        elif proximo == 'buscar':
            
            buscar = input('qual animal/produto voce esta procurando?\n ')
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
            buscar = input('informe o animal que voce deseja atualizar\n ')
            for i in range(len(rebanho)):
                if buscar == rebanho[i]:
                    index = i
                    break
        elif proximo == 'remover':
            print(rebanho)
            remover = input('qual animal voce quer remover da lista? ')
            rebanho.remove(remover)
            print('animal removido')
        
        else:
            print('animal nao encontrado')

    elif op == 2:
        usuario = input('digite seu nome de usuario: ')
        senha = input('digite sua senha: ')
        loguim = ([usuario, senha])

    elif op == 3:
        print('menu encerrado')
        break