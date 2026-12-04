from .personagem import Personagem

class Mago(Personagem):
    def __init__(self, nome):                
        super().__init__(nome, 85, 12, 120, 25, 32, 2)
  

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Ataque especial: {self._ataque_especial}\n"
            f"Mana: {self._mana}"
        )