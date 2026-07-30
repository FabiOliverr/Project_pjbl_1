#Criação do aplicativo

calculadora_fitness = True
while calculadora_fitness == True:

    #Coleta de dados iniciais:
    usuario_nome = ""
    usuario_peso = 0
    usuario_altura = 0
    atividade_fisica_usuario = False

    #Coletar dados do menu:
    usuario_imc = 0
    usuario_hidratacao = 0
    usuario_gasto_calorico = 0
    usuaio_meta_diaria = 0
    usuario_resumo = (usuario_imc,usuario_hidratacao,usuario_gasto_calorico,usuaio_meta_diaria)

    #Pedir do Usuário:
    print("\n---BEM-VINDO a sua Calculadora Fitness---")

    coleta_nome = input("\nQual o seu nome? ")#Coletand nome do usuário:

    print(f"\nOlá, {coleta_nome}!, para tirar o máximo de proveito do nosso aplicativo precisamos fazer a coleta dos seus dados!")
    usuario_nome+=coleta_nome

    print("\nVamos começar pelo seu peso!")#Coletando peso do usuário:
    coletar_peso = float(input("Qual o seu peso? "))
    while coletar_peso <=0 or coletar_peso >=300:#Criando uma estrutura de repetição com condição para o usuário seguir:
        print("\nDigite um peso válido!")
        coletar_peso = float(input("Digite novamente o peso: "))

    usuario_peso += coletar_peso

    print("\nAgora vamos para a sua altura!")#Coletando altura do usuário:

    coletar_altura = float(input("\nDigite sua altura: "))
    while coletar_altura <=0 or coletar_altura >= 2.50:#Criando uma estrutura de repetição com condição para o usuário seguir:
        print("Digite uma altura válida!")
        coletar_altura = float(input("Digite a altura novamente: "))

    usuario_altura += coletar_altura

    print(f"{usuario_nome}, você pratica atividade física?")#Coletando atividades:
    atividade_fisica = input("'Sim' para faço e 'Não' para não faço:  ")

    while atividade_fisica not in ("Sim","sim","Não", "não","Nao","nao"):
        print("Não foi possível entender sua resposta")
        atividade_fisica = input("Digite novamente sua resposta: ")

    if atividade_fisica =="Sim" or atividade_fisica == "sim":
        atividade_fisica_usuario = True
    else:
        atividade_fisica_usuario = False

    #Criando o menu:
    menu_aplicativo = True
    while menu_aplicativo == True:
        print("\nEscolha uma das funcionalidades abaixo:")
        print("\n1-IMC,"
              "\n2-Meta de hidratação.,"
              "\n3-Estimativa de gasto calórico.,"
              "\n4-Verificar meta diária de exercícios.,"
              "\n5-Apresentar resumo diário.,"
              "\n0-Sair do menu.")

        escolha_usuario = int(input("Escolha uma opção: "))

        while escolha_usuario <0 or escolha_usuario >5:#Criando uma condicional para o usuário escolher uma opção válida:
            print("ERROR:Opção escolhida inválida, tente novamente!")
            escolha_usuario = int(input("Escolha uma opção: "))

        #Condionais de escolha:
        if escolha_usuario ==1:#Acesso ao IMC:
            print("Aqui está o resultado do seu IMC. ")
            calcular_imc = usuario_peso/(usuario_altura*usuario_altura)

            if calcular_imc < 18.5:
                print("Abaixo do peso")
            elif calcular_imc >= 18.5 or calcular_imc <= 29.9:
                print("Peso Normal")
                usuario_imc += calcular_imc
            elif calcular_imc >= 30 or calcular_imc <= 34.9:
                print("Obesidade Grau 1")
                usuario_imc += calcular_imc
            elif calcular_imc >= 35 or calcular_imc <= 39.9:
                print("Obesidade Grau 2")
                usuario_imc += calcular_imc
            else:
                print("Obesidade Grau 3 (Grave ou Mórbida)")
                usuario_imc += calcular_imc
        elif escolha_usuario == 2:#Acesso a hidratação:
            print("Aqui está o resultado de sua meta de hidratação.")
            if usuario_peso > 1 or usuario_peso < 17:
                print("Quantidade de água ideal para seu peso é de 40ml por kg.")
                calcular_hidratacao = usuario_peso * 40
                usuario_hidratacao += calcular_hidratacao