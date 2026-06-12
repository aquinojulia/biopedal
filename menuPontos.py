def menu_pontos():

    # Função trajetos
    def trajeto():
        while True:
            try:
                pontoIni = input("Digite seu ponto inicial da corrida: ")

                if not pontoIni:
                    raise ValueError

                break

            except ValueError:
                print("O ponto inicial não pode ficar vazio.")

        while True:
            try:
                pontoCheg = input("Digite o ponto final da corrida: ")

                if not pontoCheg:
                    raise ValueError

                break

            except ValueError:
                print("O ponto final não pode ficar vazio.")

        while True:
            try:
                distancia = float(input("Digite a distância percorrida em KMs: "))

                if distancia <= 0:
                    raise ValueError

                break

            except ValueError:
                print("Digite uma distância válida.")

        print(f"\nSua corrida começa em {pontoIni} e termina em {pontoCheg}")
        print(f"Total percorrido = {distancia} km")

        return distancia


    # Função carbono
    def calculo_Carbono(distancia_Corrida):
        return distancia_Corrida * 120


    # Função pontos
    def calculo_Pontos(economia_Carbono):
        return economia_Carbono / 120


    # Variáveis para armazenar a última corrida
    economia_carbono = 0
    acumulo_pontos = 0


    while True:
        try:
            CorridasPontos = int(input(
                "\n********* MENU CORRIDAS E PONTOS *********\n"
                "1. Iniciar nova corrida\n"
                "2. Ver economia de CO2 e pontos\n"
                "3. Sair\n"
                "Digite uma opção: "
            ))

            if CorridasPontos == 1:
                distancia = trajeto()

                economia_carbono = calculo_Carbono(distancia)
                acumulo_pontos = calculo_Pontos(economia_carbono)

                print(
                    f"\nVocê acumulou {acumulo_pontos:.0f} pontos "
                    f"por ter economizado {economia_carbono:.0f} kg de CO₂."
                )

            elif CorridasPontos == 2:

                if economia_carbono == 0:
                    print("Nenhuma corrida foi registrada ainda.")
                else:
                    print(
                        f"\nEconomia de CO₂: {economia_carbono:.0f} kg"
                    )
                    print(
                        f"Pontos acumulados: {acumulo_pontos:.0f}"
                    )

            elif CorridasPontos == 3:
                print("Voltando ao menu principal.")
                break

            else:
                print("Opção inválida. Digite 1, 2 ou 3.")

        except ValueError:
            print("Digite apenas números.")