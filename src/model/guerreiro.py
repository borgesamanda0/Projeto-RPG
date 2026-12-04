from .personagem import Personagem

class Guerreiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, 180, 14, 60, 20, 22, 8)
  
    

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Ataque especial: {self._ataque_especial}\n"
            f"Mana: {self._mana}"
        )