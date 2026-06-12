from cadastroEmpresa import cadastro_empresa
from cadastroUsuario import cadastro_usuario


print(""" 
      
 /$$$$$$$  /$$           /$$$$$$$                 /$$           /$$
| $$__  $$|__/          | $$__  $$               | $$          | $$
| $$  \ $$ /$$  /$$$$$$ | $$  \ $$ /$$$$$$   /$$$$$$$  /$$$$$$ | $$
| $$$$$$$ | $$ /$$__  $$| $$$$$$$//$$__  $$ /$$__  $$ |____  $$| $$
| $$__  $$| $$| $$  \ $$| $$____/| $$$$$$$$| $$  | $$  /$$$$$$$| $$
| $$  \ $$| $$| $$  | $$| $$     | $$_____/| $$  | $$ /$$__  $$| $$
| $$$$$$$/| $$|  $$$$$$/| $$     |  $$$$$$$|  $$$$$$$|  $$$$$$$| $$
|_______/ |__/ \______/ |__/      \_______/ \_______/ \_______/|__/
      
                                                                   """)

menu = """
********** MENU **********
1. Empresa
2. Pessoa Física
3. Sair
"""

while True:
    print(menu)

    try:
        opcao = int(input("Digite uma opção: "))

        match opcao:
            case 1:
                cadastro_empresa(menu)

            case 2:
                cadastro_usuario()

            case 3:
                print("Encerrando...")
                break

            case _:
                print("Opção inválida.")

    except ValueError:
        print("Digite apenas números.")