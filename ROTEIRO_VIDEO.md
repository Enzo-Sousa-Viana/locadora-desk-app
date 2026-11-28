# Roteiro do vídeo (máx. 3 min, YouTube)

Dica: ensaie uma vez cronometrando. Deixe o app já aberto e o diagrama UML em outra aba.

| Tempo | O que mostrar | O que falar |
|---|---|---|
| 0:00–0:15 | Tela do app | "Este é meu projeto Desk App I: uma locadora de veículos em Python com Tkinter." |
| 0:15–1:00 | **UML** (`docs/diagrama.md` no GitHub) | Aponte cada relação: herança (Pessoa→Cliente; Veiculo→Carro/Moto/Caminhão), composição (Cliente–Endereço; Locação–Adicionais), associação (Locação→Cliente e Veículo), dependência (Locadora→CalculadoraMulta/GeradorRecibo), polimorfismo (`calcular_valor`). |
| 1:00–1:20 | Aba **Clientes** | Cadastre um cliente. Mostre que CPF inválido dá erro. |
| 1:20–1:50 | Aba **Veículos** | Cadastre uma moto. Selecione veículos e clique em **Simular** com 5 dias: o mesmo método dá valores diferentes (polimorfismo). |
| 1:50–2:30 | Aba **Locações** | Registre locação com Seguro/GPS. Tente alugar o mesmo veículo de novo (indisponível). Devolva com 2 dias de atraso: mostre o recibo com multa. |
| 2:30–2:50 | Terminal | `python -m unittest discover -v` mostrando os testes passando. |
| 2:50–3:00 | Repositório | Mostre que o repositório é público e encerre. |

## Checklist de entrega
- [ ] Repositório criado no GitHub e **público**
- [ ] Vídeo no YouTube com até 3 min (pode ser "não listado")
- [ ] Colar na plataforma o link do vídeo **e** o link do repositório
