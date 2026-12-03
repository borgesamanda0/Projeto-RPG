from model.clerigo import Clerigo

def mostrar_menu_inicial():
    print("\n=== Menu ===")
    print("1 - Iniciar jogo")
    print("2 - Sair")

    escolha = int(input("Escolha uma opção: "))

    return escolha

def solicitar_nomes_personagens():
    print("\n=== Nomeie seus personagens: ===")

    nome_guerreiro = input("Dê um nome para o(a) seu(sua) guerreiro(a): ")
    nome_mago = input("Dê um nome para o(a) seu(sua) mago(a): ")
    nome_clerigo = input("Dê um nome para o(a) seu(sua) clerigo(a): ")

    return nome_guerreiro, nome_mago, nome_clerigo

def mostrar_menu_acao(personagem):
    print("\n=== Escolha uma ação ===")
    print("1 - Ataque")
    print("2 - Ataque Especial")
    print("3 - Usar Poção de Cura")
    print("4 - Usar Poção de Mana")

    if isinstance(personagem, Clerigo):
        print("5 - Curar Aliado")

    escolha = int(input("Escolha uma opção: "))

    return escolha