from menuPontos import menu_pontos

def cadastro_usuario ():

    dados_usuarios = {
        "Nome": "", 
        "Endereco": "", 
        "Idade": "", 
        "Email": ""
        }

    # Nome
    while True:
            try:
                dados_usuarios["Nome"] = input("Digite seu nome: ")

                if not dados_usuarios["Nome"].replace(" ", "").isalpha():
                    raise ValueError

                break

            except ValueError:
                print("Nome inválido. Digite apenas letras.")

    # Endereço
    while True:
            try:
                dados_usuarios["Endereco"] = input("Digite seu endereço: ")

                if not dados_usuarios["Endereco"]:
                    raise ValueError

                break

            except ValueError:
                print("O endereço não pode ficar vazio.")

    # Idade
    while True:
            try:
                dados_usuarios["Idade"] = int(input("Digite sua idade: "))

                if dados_usuarios["Idade"] <= 0:
                    raise ValueError

                break

            except ValueError:
                print("Digite uma idade válida.")

    # Email
    while True:
            try:
                dados_usuarios["Email"] = input("Digite seu email: ")

                if (
                    "@" not in dados_usuarios["Email"]
                    or "." not in dados_usuarios["Email"]
                ):
                    raise ValueError

                break

            except ValueError:
                print("Digite um email válido.")

    print("\nCadastro realizado com sucesso!")


    menu_usuario = """
    *************** MENU ***************

    Selecione uma das opções:

    1. Ver perfil
    2. Cupons disponíveis
    3. Corridas e Pontos
    4. Planos
    5. Sair
    """

    opcao_usuario = 0

    while opcao_usuario != 5:
        print(menu_usuario)

        while True:
            try:
                opcao_usuario = int(input("Digite uma opção: "))

                if opcao_usuario not in [1, 2, 3, 4, 5]:
                    raise ValueError

                break

            except ValueError:
                print("ERRO! Digite uma opção válida (1 a 5)!")

        match opcao_usuario:

            case 1:
                print("\n===== PERFIL =====")
                print(f"Nome: {dados_usuarios['Nome']}")
                print(f"Endereço: {dados_usuarios['Endereco']}")
                print(f"Idade: {dados_usuarios['Idade']}")
                print(f"Email: {dados_usuarios['Email']}")

            case 2:
                print("Cupom empresa x alimenticia: 15% de desconto")
                print("Cupom empresa y vestuario: 25% de desconto")

            case 3:
                menu_pontos()
                break

            case 4:
                while True:
                    try:
                        planos = int(input(
                            "\nEscolha um tipo de plano:"
                            "\n1. Ouro (R$20.00)"
                            "\n2. Prata (R$15.00)"
                            "\n3. Bronze (R$10.00)"
                            "\n4. Sair"
                            "\nDigite sua opção: "
                        ))

                        if planos == 4:
                            print("Voltando ao menu principal.")
                            break

                        elif planos in [1, 2, 3]:

                            while True:
                                escolha = input(
                                    "Tem certeza da escolha? (sim/não): "
                                ).strip().lower()

                                if escolha == "sim":
                                    print("Obrigada! Sua escolha sempre vai fazer a diferença.")
                                    break

                                elif escolha == "não" or escolha == "nao":
                                    print("Vamos escolher novamente então.")
                                    break

                                else:
                                    print("Digite apenas 'sim' ou 'não'.")

                            if escolha == "sim":
                                break

                        else:
                            print("Opção inválida. Escolha um número de 1 a 4.")

                    except ValueError:
                        print("ERRO! Digite apenas números.")

            case 5:
                print("ENCERRANDO...")
                break

            case _:
                print("Opção inválida.")