from modelo.endereco import Endereco
from modelo.pessoa import Pessoa


class Cliente(Pessoa):
    def __init__(self, nome: str, cpf: str, telefone: str, rua: str, cidade: str):
        super().__init__(nome, cpf)
        self.telefone = telefone
        self.endereco = Endereco(rua, cidade)  # COMPOSIÇÃO: criado dentro do Cliente

    def papel(self) -> str:
        return "Cliente"
