from .personagem import Personagem

class Inimigo(Personagem):
    def __init__(self, nome):
        super().__init__(nome, 240, 18, 0, 0, 28, 4)
        #