from typing import override

from model.pocoes import pocao_cura, pocao_mana

cura = pocao_cura
mana = pocao_mana


class Personagem():
    def __init__(self, nome: str, vida_maxima: int, ataque_normal, mana: int, custo_mana: int, ataque_especial, defesa: int) -> None:
        self._personagem_nome: str = nome
        self._vida_maxima: int =  vida_maxima
        self._vida_atual: int = vida_maxima
        self._ataque_normal = ataque_normal
        self._mana: int = mana
        self._custo_mana: int = custo_mana
        self._ataque_especial = ataque_especial
        self._defesa: int = defesa

    def ataque_normal(self):
        return self._ataque_normal

    def __ataque_especial_uso_mana(self) -> bool:
        if self._mana >= self._custo_mana:
            self._mana -= self._custo_mana
            return True

        print("Falha ao atacar. Mana insuficiente.")
        return False

    def ataque_especial(self):
        if self.__ataque_especial_uso_mana():
            return self._ataque_especial
        
        return 0

    def recebe_ataque_normal(self, inimigo: Personagem) -> None:
        self._vida_atual = max(0, self._vida_atual - (inimigo._ataque_normal - self._defesa))

    def recebe_ataque_especial(self, inimigo: Personagem) -> None:
        self._vida_atual = max(0, self._vida_atual - (inimigo._ataque_especial - self._defesa))

    def personagem_vivo(self) -> bool:
        return self._vida_atual > 0

    def usar_pocao_vida(self, cura):
        self._vida_atual = min(self._vida_maxima, self._vida_atual + cura)

    def usar_pocao_mana(self, mana):
        self._vida_atual = min(self._mana, self._mana + mana)


    
    # Talvez seja redundante nesse momento - TESTAR
    # def receber_cura(self, quantidade):
    #     self._vida_atual = min(self._vida_maxima, self._vida_atual + quantidade)
  

    @override
    def __str__(self) -> str:
        return (
            f"Nome: {self._personagem_nome}\n"
            f"Vida: {self._vida_atual}/{self._vida_maxima}\n"
            f"Ataque: {self._ataque_normal}\n"
            f"Custo de mana: {self._custo_mana}"
        )
