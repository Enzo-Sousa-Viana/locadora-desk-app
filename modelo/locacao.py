import itertools
from datetime import date

from modelo.cliente import Cliente
from modelo.veiculo import Veiculo


class AdicionalLocacao:
    """Parte de Locacao (COMPOSIÇÃO): só é criado por Locacao e morre com ela."""

    def __init__(self, descricao: str, valor: float):
        self.descricao = descricao
        self.valor = valor


class Locacao:
    _ids = itertools.count(1)

    def __init__(self, cliente: Cliente, veiculo: Veiculo, dias: int):
        if dias <= 0:
            raise ValueError("Dias deve ser maior que zero.")
        self.id = next(Locacao._ids)
        self.cliente = cliente      # ASSOCIAÇÃO
        self.veiculo = veiculo      # ASSOCIAÇÃO
        self.dias = dias
        self.data_inicio = date.today()
        self.adicionais: list[AdicionalLocacao] = []  # COMPOSIÇÃO
        self.ativa = True
        self.multa = 0.0

    def adicionar_adicional(self, descricao: str, valor: float):
        """A Locacao é quem cria e possui os adicionais (composição)."""
        self.adicionais.append(AdicionalLocacao(descricao, valor))

    def encerrar(self, multa: float):
        self.ativa = False
        self.multa = multa

    def total(self) -> float:
        """Chama calcular_valor() do veículo: o método executado depende do tipo real (polimorfismo)."""
        extras = sum(a.valor for a in self.adicionais)
        return self.veiculo.calcular_valor(self.dias) + extras + self.multa
