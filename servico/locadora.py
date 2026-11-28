from modelo.cliente import Cliente
from modelo.locacao import Locacao
from modelo.veiculo import Veiculo, Carro, Moto, Caminhao
from servico.calculadora_multa import CalculadoraMulta
from servico.gerador_recibo import GeradorRecibo


class Locadora:
    """Regras de negócio. Mantém Clientes, Veículos e Locações (ASSOCIAÇÕES)."""

    def __init__(self):
        self.clientes: list[Cliente] = []
        self.veiculos: list[Veiculo] = []
        self.locacoes: list[Locacao] = []

    def cadastrar_cliente(self, c: Cliente):
        if any(x.cpf == c.cpf for x in self.clientes):
            raise ValueError("Já existe cliente com este CPF.")
        self.clientes.append(c)

    def cadastrar_veiculo(self, v: Veiculo):
        if any(x.placa == v.placa for x in self.veiculos):
            raise ValueError("Já existe veículo com esta placa.")
        self.veiculos.append(v)

    def alugar(self, cliente, veiculo, dias, adicionais=()):
        """adicionais: sequência de tuplas (descricao, valor)."""
        if cliente is None:
            raise ValueError("Selecione um cliente.")
        if veiculo is None:
            raise ValueError("Selecione um veículo.")
        if not veiculo.disponivel:
            raise ValueError("Veículo indisponível.")
        locacao = Locacao(cliente, veiculo, dias)
        for descricao, valor in adicionais:
            locacao.adicionar_adicional(descricao, valor)
        veiculo.disponivel = False
        self.locacoes.append(locacao)
        return locacao

    def devolver(self, locacao: Locacao, dias_atraso: int) -> str:
        """Usa CalculadoraMulta e GeradorRecibo só durante a execução (DEPENDÊNCIA)."""
        if not locacao.ativa:
            raise ValueError("Locação já encerrada.")
        multa = CalculadoraMulta().calcular(locacao.veiculo, dias_atraso)
        locacao.encerrar(multa)
        locacao.veiculo.disponivel = True
        return GeradorRecibo().gerar(locacao)

    def veiculos_disponiveis(self):
        return [v for v in self.veiculos if v.disponivel]

    def carregar_dados_exemplo(self):
        self.cadastrar_cliente(Cliente("Maria Souza", "12345678901", "(61) 99999-0001", "SQN 205", "Brasília"))
        self.cadastrar_veiculo(Carro("ABC1D23", "Onix", 150, 4))
        self.cadastrar_veiculo(Moto("MOT4B56", "CG 160", 80, 160))
        self.cadastrar_veiculo(Caminhao("CAM7C89", "Volvo FH", 400, 12000))
