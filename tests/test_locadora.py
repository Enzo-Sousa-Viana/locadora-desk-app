import unittest

from modelo.cliente import Cliente
from modelo.locacao import Locacao
from modelo.pessoa import Pessoa
from modelo.veiculo import Carro, Moto, Caminhao, Veiculo
from servico.locadora import Locadora


class TestModelo(unittest.TestCase):
    def test_classes_abstratas_nao_instanciam(self):
        with self.assertRaises(TypeError):
            Veiculo("X", "Y", 10)
        with self.assertRaises(TypeError):
            Pessoa("Ana", "12345678901")

    def test_polimorfismo_calculo(self):
        self.assertEqual(Carro("AAA1A11", "Onix", 100, 4).calcular_valor(3), 300)
        self.assertEqual(Moto("BBB2B22", "CG", 100, 160).calcular_valor(5), 450)
        self.assertEqual(Moto("BBB2B22", "CG", 100, 160).calcular_valor(4), 400)
        self.assertEqual(Caminhao("CCC3C33", "FH", 100, 10000).calcular_valor(2), 1000)

    def test_heranca(self):
        c = Cliente("Ana", "12345678901", "1", "Rua X", "DF")
        self.assertIsInstance(c, Pessoa)
        self.assertEqual(c.papel(), "Cliente")

    def test_composicao(self):
        c = Cliente("Ana", "12345678901", "1", "Rua X", "DF")
        self.assertEqual(c.endereco.cidade, "DF")
        l = Locacao(c, Carro("AAA1A11", "Onix", 100, 4), 2)
        l.adicionar_adicional("Seguro", 30)
        self.assertEqual(l.total(), 230)

    def test_validacoes(self):
        with self.assertRaises(ValueError):
            Cliente("Zé", "123", "", "", "")
        with self.assertRaises(ValueError):
            Carro("AAA1A11", "Onix", 0, 4)


class TestLocadora(unittest.TestCase):
    def setUp(self):
        self.loc = Locadora()
        self.cliente = Cliente("Ana", "12345678901", "1", "Rua X", "DF")
        self.carro = Carro("AAA1A11", "Onix", 100, 4)
        self.loc.cadastrar_cliente(self.cliente)
        self.loc.cadastrar_veiculo(self.carro)

    def test_duplicados(self):
        with self.assertRaises(ValueError):
            self.loc.cadastrar_cliente(Cliente("Outra", "12345678901", "", "", ""))
        with self.assertRaises(ValueError):
            self.loc.cadastrar_veiculo(Carro("AAA1A11", "X", 50, 4))

    def test_alugar_e_indisponibilidade(self):
        self.loc.alugar(self.cliente, self.carro, 3)
        self.assertFalse(self.carro.disponivel)
        with self.assertRaises(ValueError):
            self.loc.alugar(self.cliente, self.carro, 1)

    def test_devolver_com_multa(self):
        l = self.loc.alugar(self.cliente, self.carro, 3)
        recibo = self.loc.devolver(l, 2)  # multa = 100 * 1.5 * 2
        self.assertEqual(l.multa, 300)
        self.assertEqual(l.total(), 600)
        self.assertTrue(self.carro.disponivel)
        self.assertIn("TOTAL", recibo)
        with self.assertRaises(ValueError):
            self.loc.devolver(l, 0)


if __name__ == "__main__":
    unittest.main()
