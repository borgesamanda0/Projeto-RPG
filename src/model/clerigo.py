from .personagem import Personagem

class Clerigo(Personagem):
    def __init__(self, nome):
        self._custo_cura_especial = 40
        self._cura = 20
        super().__init__(nome, 120, 8, 140, 25, 14, 4)

    def cura_uso_mana(self):
        if self._mana >= self._custo_cura_especial:
            self._mana -= self._custo_cura_especial
            return True
                    
        print("Falha ao curar. Mana insuficiente.")
        return False


    def cura_aliado(self, aliado):
        if self.cura_uso_mana():
            aliado.receber_cura(self._cura)


    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Ataque especial: {self._ataque_especial}\n"
            f"Mana: {self._mana}"
        )