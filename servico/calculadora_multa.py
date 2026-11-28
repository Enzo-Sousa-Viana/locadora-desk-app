from modelo.veiculo import Veiculo


class CalculadoraMulta:
    """Classe auxiliar usada pela Locadora (DEPENDÊNCIA)."""

    FATOR = 1.5

    def calcular(self, veiculo: Veiculo, dias_atraso: int) -> float:
        if dias_atraso <= 0:
            return 0.0
        return veiculo.diaria_base * self.FATOR * dias_atraso
