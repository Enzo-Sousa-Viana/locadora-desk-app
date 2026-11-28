from modelo.locacao import Locacao


class GeradorRecibo:
    """Classe auxiliar usada pela Locadora (DEPENDÊNCIA)."""

    def gerar(self, l: Locacao) -> str:
        linhas = [
            f"===== RECIBO DE LOCAÇÃO #{l.id} =====",
            f"Cliente : {l.cliente.nome}",
            f"Veículo : {l.veiculo}",
            f"Início  : {l.data_inicio}",
            f"Dias    : {l.dias}",
            f"Base    : R$ {l.veiculo.calcular_valor(l.dias):.2f}",
        ]
        for a in l.adicionais:
            linhas.append(f"+ {a.descricao:<10} R$ {a.valor:.2f}")
        if l.multa > 0:
            linhas.append(f"Multa   : R$ {l.multa:.2f}")
        linhas.append(f"TOTAL   : R$ {l.total():.2f}")
        return "\n".join(linhas)
