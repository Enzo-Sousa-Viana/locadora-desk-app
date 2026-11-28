from abc import ABC, abstractmethod


class Pessoa(ABC):
    """Classe abstrata base (HERANÇA)."""

    def __init__(self, nome: str, cpf: str):
        if not nome or not nome.strip():
            raise ValueError("Nome é obrigatório.")
        if not (cpf.isdigit() and len(cpf) == 11):
            raise ValueError("CPF deve ter 11 dígitos numéricos.")
        self.nome = nome.strip()
        self.cpf = cpf

    @abstractmethod
    def papel(self) -> str:
        """Cada subclasse define o seu papel (POLIMORFISMO)."""

    def __str__(self):
        return f"{self.nome} ({self.cpf})"
