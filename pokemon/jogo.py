class pokemon:
    tipo: str
    nome:str
    nivel:int
    hp:int
    ataque:int

    def __init__(self,tipo,nome,nivel,hp,ataque):
        self.tipo = tipo
        self.nome = nome
        self.nivel = nivel
        self.hp = hp
        self.ataque = ataque

    def subir_nivel(self):
        self.nivel += 1
        self.ataque+= 5
        self.hp += 10

    def pokedex(self):
        print(f"esse pokemon é um {self.tipo}"+
                f"{self.nome} tem {self.ataque} de ataque"+
                f"{self.hp} de vida e está no nivel {self.nivel}"
              )