rapazes = {'Gabriel':'21','Fabricio': '20','Matheus': '20','Diogo': '19'}

print("\n--- Lista de Pessoas ---")
for nome, idade in rapazes.items():
    print(f"Nome: {nome} | Idade: {idade}")
    print("-----------------------\n")

while True:

    escolha = int(input('1: ADICIONAR ,2: REMOVER ,3: MOSTRAR, 4: SAIR\nEscolha uma opção: '))
    if escolha == 1:
        add_rapaz = input('Digite o nome para adicionar: ').capitalize()
        add_idade = input('Digite a idade: ')
        rapazes[add_rapaz] = add_idade
        print(f'Cadastro realizado: {add_rapaz}')

    elif escolha == 2:
        eliminar = input('Digite o nome para remover: ').capitalize()
        if eliminar in rapazes:
            del rapazes[eliminar]
            print(f'Registro removido: {eliminar}')
        else:
            print('Nome não encontrado no cadastro.')

    elif escolha == 3:
        mostragem = str(input('\nDeseja visualizar uma pessoa específica ou a lista completa? '
                             '\nDigite o nome ou digite 2 para listar todos: ').capitalize())
        if mostragem == '2':
                print("\n--- Lista de Pessoas ---")
                for nome, idade in rapazes.items():
                    print(f"Nome: {nome} | Idade: {idade}")
                print("-----------------------\n")
        else:
            for nome, idade in rapazes.items():
                    if nome == mostragem.capitalize():
                        print(f"Nome: {nome} | Idade: {idade}")

    elif escolha == 4:
        print("Encerrando o sistema...")
        break