# Diagrama UML (Mermaid)

O GitHub renderiza este diagrama automaticamente. Para o vídeo, abra este arquivo no GitHub
ou cole o código em https://mermaid.live e exporte como imagem.

```mermaid
classDiagram
    class Pessoa {
        <<abstract>>
        +nome: str
        +cpf: str
        +papel()* str
    }
    class Cliente {
        +telefone: str
        +papel() str
    }
    class Endereco {
        +rua: str
        +cidade: str
    }
    class Veiculo {
        <<abstract>>
        +placa: str
        +modelo: str
        +diaria_base: float
        +disponivel: bool
        +calcular_valor(dias)* float
        +tipo()* str
        +detalhe()* str
    }
    class Carro {
        +portas: int
        +calcular_valor(dias) float
    }
    class Moto {
        +cilindradas: int
        +calcular_valor(dias) float
    }
    class Caminhao {
        +capacidade_kg: int
        +calcular_valor(dias) float
    }
    class Locacao {
        +id: int
        +dias: int
        +data_inicio: date
        +ativa: bool
        +multa: float
        +adicionar_adicional(descricao, valor)
        +encerrar(multa)
        +total() float
    }
    class AdicionalLocacao {
        +descricao: str
        +valor: float
    }
    class Locadora {
        +cadastrar_cliente(c)
        +cadastrar_veiculo(v)
        +alugar(cliente, veiculo, dias, adicionais) Locacao
        +devolver(locacao, dias_atraso) str
        +veiculos_disponiveis() list
    }
    class CalculadoraMulta {
        +calcular(veiculo, dias_atraso) float
    }
    class GeradorRecibo {
        +gerar(locacao) str
    }

    Pessoa <|-- Cliente : herança
    Veiculo <|-- Carro : herança
    Veiculo <|-- Moto : herança
    Veiculo <|-- Caminhao : herança
    Cliente *-- "1" Endereco : composição
    Locacao *-- "0..*" AdicionalLocacao : composição
    Locacao --> "1" Cliente : associação
    Locacao --> "1" Veiculo : associação
    Locadora o-- "0..*" Cliente
    Locadora o-- "0..*" Veiculo
    Locadora o-- "0..*" Locacao
    Locadora ..> CalculadoraMulta : dependência
    Locadora ..> GeradorRecibo : dependência
    CalculadoraMulta ..> Veiculo : dependência
    GeradorRecibo ..> Locacao : dependência
```
