from abc import ABC, abstractmethod


class Veiculo(ABC):
    """Classe abstrata: define o contrato que Carro, Moto e Caminhao implementam."""

    def __init__(self, placa: str, modelo: str, diaria_base: float):
        if not placa or not placa.strip():
            raise ValueError("Placa é obrigatória.")
        if not modelo or not modelo.strip():
            raise ValueError("Modelo é obrigatório.")
        if diaria_base <= 0:
            raise ValueError("Diária deve ser maior que zero.")
        self.placa = placa.strip().upper()
        self.modelo = modelo.strip()
        self.diaria_base = diaria_base
        self.disponivel = True

    @abstractmethod
    def calcular_valor(self, dias: int) -> float:
        """POLIMORFISMO: cada tipo de veículo calcula o valor de um jeito."""

    @abstractmethod
    def tipo(self) -> str: ...

    @abstractmethod
    def detalhe(self) -> str: ...

    def __str__(self):
        return f"{self.tipo()} {self.modelo} [{self.placa}]"


class Carro(Veiculo):
    def __init__(self, placa, modelo, diaria_base, portas: int):
        super().__init__(placa, modelo, diaria_base)
        if not 2 <= portas <= 5:
            raise ValueError("Portas deve estar entre 2 e 5.")
        self.portas = portas

    def calcular_valor(self, dias):
        return self.diaria_base * dias

    def tipo(self):
        return "Carro"

    def detalhe(self):
        return f"{self.portas} portas"


class Moto(Veiculo):
    def __init__(self, placa, modelo, diaria_base, cilindradas: int):
        super().__init__(placa, modelo, diaria_base)
        if cilindradas <= 0:
            raise ValueError("Cilindradas deve ser maior que zero.")
        self.cilindradas = cilindradas

    def calcular_valor(self, dias):
        """Moto: 10% de desconto para locações de 5 dias ou mais."""
        total = self.diaria_base * dias
        return total * 0.90 if dias >= 5 else total

    def tipo(self):
        return "Moto"

    def detalhe(self):
        return f"{self.cilindradas} cc"


class Caminhao(Veiculo):
    TAXA_POR_TONELADA = 40.0

    def __init__(self, placa, modelo, diaria_base, capacidade_kg: int):
        super().__init__(placa, modelo, diaria_base)
        if capacidade_kg <= 0:
            raise ValueError("Capacidade deve ser maior que zero.")
        self.capacidade_kg = capacidade_kg

    def calcular_valor(self, dias):
        """Caminhão: diária base + taxa por tonelada de capacidade, por dia."""
        return (self.diaria_base + self.TAXA_POR_TONELADA * self.capacidade_kg / 1000) * dias

    def tipo(self):
        return "Caminhão"

    def detalhe(self):
        return f"{self.capacidade_kg} kg"
