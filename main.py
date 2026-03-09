usuarios = []

while True:
    print("\n---Sistema de cadastro---")
    print("1 - cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        idade = input("Digite a idade: ")

        usuario = {
            "nome": nome,
            "idade": idade
        }

    elif opcao == "2":
        print("\n---Lista de Usuários---")
        for u in usuarios:
           print(f"Nome:{u['nome']} | Idade: {u['idade']} ")  

    elif opcao == "3":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")          