def mostrar_menu():
    print(f'\n1 Cadastrar Pessoa')
    print(f'2 Mostrar Candidatos')
    print(f'3 Mostrar Estatísticas')
    print(f'0 Sair')

def cadastrar_pessoa(lista):
    pessoa = {}
    nome = input('Digite seu nome: ')
    idade = int(input('Digite sua idade: '))
    pessoa['nome'] = nome
    pessoa['idade'] = idade
    lista.append(pessoa)

def informacoes(lista):
    if lista:
            for pessoa in lista:
                print(f"Nome: {pessoa['nome']} | Idade: {pessoa['idade']}")
    else:
        print('Não há nenhuma informação.')

def estatisticas(lista):
    if lista:
            quantidade = len(lista)
            soma_idades = sum(pessoa['idade'] for pessoa in lista)
            media = soma_idades / quantidade
            maior_idade = max(pessoa['idade'] for pessoa in lista)
            menor_idade = min(pessoa['idade'] for pessoa in lista)

            print(f'Quantidade de pessoas: {quantidade}')
            print(f'A média das idades é: {media}')
            print(f'A maior idade é: {maior_idade}')
            print(f'A menor idade é {menor_idade}')
    else:
        print('Não há informações.')

lista = []

while True:
    mostrar_menu()
    opcao = int(input('Digite uma opção: '))

    if opcao == 1:
        cadastrar_pessoa(lista)

    elif opcao == 2:
        informacoes(lista)
    
    elif opcao == 3:
        estatisticas(lista)
    
    elif opcao == 0:
        print('Fechando o programa...')
        break

    else:
        print('Opção inválida')

