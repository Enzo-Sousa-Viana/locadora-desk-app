class Endereco:
    """Parte de Cliente (COMPOSIÇÃO): só existe dentro de um Cliente."""

    def __init__(self, rua: str, cidade: str):
        self.rua = rua
        self.cidade = cidade

    def __str__(self):
        return f"{self.rua} - {self.cidade}"
