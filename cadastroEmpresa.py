def cadastro_empresa(menu):

    opcao_empresa = 0
    dados_empresa = {
        "Nome da empresa": "",
        "Endereco": "",
        "CNPJ": "",
        "Email corporativo": ""
    }

   
    print("\n--- CADASTRO DE EMPRESA ---")

    while True:
        try:
            dados_empresa["Nome da empresa"] = input("Digite o nome da sua empresa: ")
            if (
                not dados_empresa["Nome da empresa"]
                or not dados_empresa["Nome da empresa"].replace(" ", "").isalpha()
            ):
                raise ValueError
            break
        except ValueError:
            print("Nomes devem conter apenas letras.")

    while True:
        try:
            dados_empresa["Endereco"] = input("Digite o endereço: ")
            if not dados_empresa["Endereco"]:
                raise ValueError
            break
        except ValueError:
            print("O endereço não pode ficar vazio.")

    while True:
        try:
            dados_empresa["CNPJ"] = int(input("Digite o CNPJ: "))
            if dados_empresa["CNPJ"] <= 0:
                raise ValueError
            break
        except ValueError:
            print("Digite apenas números válidos para o CNPJ.")

    while True:
        try:
            dados_empresa["Email corporativo"] = input("Digite o email corporativo: ")
            if (
                "@" not in dados_empresa["Email corporativo"]
                or "." not in dados_empresa["Email corporativo"]
            ):
                raise ValueError
            break
        except ValueError:
            print("Digite um email válido.")

    print("\nCadastro realizado com sucesso!")

   
    menu_empresa = """
******** MENU EMPRESA ********
1. Visualizar perfil empresarial
2. Cupons já utilizados na empresa
3. Sair
"""

    while opcao_empresa != 3:
        print(menu_empresa)

        while True:
            try:
                opcao_empresa = int(input("Digite uma opção: "))
                break
            except ValueError:
                print("ERRO! Digite uma opção válida!")

        match opcao_empresa:
            case 1:
                print("\n===== PERFIL =====")
                print(f"Nome da empresa: {dados_empresa['Nome da empresa']}")
                print(f"Endereço: {dados_empresa['Endereco']}")
                print(f"CNPJ: {dados_empresa['CNPJ']}")
                print(f"Email corporativo: {dados_empresa['Email corporativo']}")

            case 2:
                print("Cupom empresa x alimenticia: 15% de desconto")
                print("Cupom empresa y vestuario: 25% de desconto")

            case 3:
                print("Saindo do menu empresarial...")
                break