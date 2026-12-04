from model.guerreiro import Guerreiro
from model.mago import Mago
from model.clerigo import Clerigo
from view.menus import mostrar_menu_acao, mostrar_menu_acao, solicitar_nomes_personagens

def criar_grupo():
    nomes = solicitar_nomes_personagens()

    guerreiro = Guerreiro(nomes[0])
    mago = Mago(nomes[1])
    clerigo = Clerigo(nomes[2])

    grupo: list[Clerigo | Guerreiro | Mago] = [guerreiro, mago, clerigo]

