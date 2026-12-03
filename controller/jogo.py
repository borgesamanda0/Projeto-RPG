from model.guerreiro import Guerreiro
from model.mago import Mago
from model.clerigo import Clerigo
import view.menus

def criar_grupo():
    nomes = view.menus.solicitar_nomes_personagens()

    guerreiro = Guerreiro(nomes[0])
    mago = Mago(nomes[1])
    clerigo = Clerigo(nomes[2])

    grupo = [guerreiro, mago, clerigo]

    return grupo

