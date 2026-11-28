# Locadora de Veículos (Desktop App em Python)

Projeto da avaliação **Desk App I**. Aplicativo desktop (Tkinter) para cadastrar clientes e veículos,
registrar locações com adicionais e devolver com cálculo de multa e recibo.

## Como executar
Requer Python 3.10+ (Tkinter já vem com o Python no Windows/macOS; no Linux: `sudo apt install python3-tk`).

```bash
python main.py                      # abre o aplicativo
python -m unittest discover -v      # roda os testes
```

## Relações de POO (onde encontrar no código)
| Relação | Onde |
|---|---|
| **Herança** | `Pessoa → Cliente` · `Veiculo → Carro / Moto / Caminhao` (`modelo/`) |
| **Polimorfismo** | `Veiculo.calcular_valor()` é implementado de forma diferente em cada subclasse; `Locacao.total()` chama sem saber o tipo |
| **Composição** | `Cliente` cria seu `Endereco` · `Locacao` cria seus `AdicionalLocacao` |
| **Associação** | `Locacao` → `Cliente` e `Locacao` → `Veiculo`; `Locadora` guarda as listas |
| **Dependência** | `Locadora.devolver()` usa `CalculadoraMulta` e `GeradorRecibo` só durante a execução |

## Estrutura
```
main.py            ponto de entrada
modelo/            classes de domínio (pessoa, cliente, endereco, veiculo, locacao)
servico/           regras de negócio (locadora, calculadora_multa, gerador_recibo)
gui/               telas Tkinter (uma aba por funcionalidade)
tests/             testes automatizados (unittest)
docs/              diagrama UML (Mermaid e PlantUML)
```

## UML
Veja [docs/diagrama.md](docs/diagrama.md) (renderizado automaticamente no GitHub).
