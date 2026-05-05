op = 999
adm =[]
usuario = []
rebanho = []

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
        proximo = input('o que voce quer fazer agora (cadastrar, buscar, atualizar ou remover) ')

    elif proximo == cadastrar:
        cadastrar = input('qual animal voce vai cadastrar? ')
        rebanho.insert(cadastrar)
        print(rebanho)

    elif op == 2:
        usuario = input('digite seu nome de usuario: ')
        senha = input('digite sua senha: ')
        loguim = ([usuario, senha])
    
    elif op == 3:
        print('menu encerrado')
        break