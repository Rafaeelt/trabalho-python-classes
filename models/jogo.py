class Jogo:
    def __init__(self, titulo, plataforma, ano):
        self.titulo = titulo
        self.plataforma = plataforma
        self.ano = ano

    def para_dict(self):
        return {
            "titulo": self.titulo,
            "plataforma": self.plataforma,
            "ano": self.ano
        }

    @staticmethod
    def de_dict(dados):
        return Jogo(dados['titulo'], dados['plataforma'], dados['ano'])