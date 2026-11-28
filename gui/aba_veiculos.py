from tkinter import ttk, messagebox

from gui import util
from modelo.veiculo import Carro, Moto, Caminhao

TIPOS = {"Carro": ("Portas:", Carro), "Moto": ("Cilindradas:", Moto),
         "Caminhão": ("Capacidade (kg):", Caminhao)}


class AbaVeiculos(ttk.Frame):
    def __init__(self, pai, locadora):
        super().__init__(pai, padding=10)
        self.locadora = locadora

        form = ttk.Frame(self)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)
        ttk.Label(form, text="Tipo:").grid(row=0, column=0, sticky="w")
        self.tipo = ttk.Combobox(form, values=list(TIPOS), state="readonly", width=37)
        self.tipo.current(0)
        self.tipo.grid(row=0, column=1, sticky="ew", pady=2, padx=6)
        self.tipo.bind("<<ComboboxSelected>>", self._trocar_tipo)
        self.placa = util.campo(form, 1, "Placa:")
        self.modelo = util.campo(form, 2, "Modelo:")
        self.diaria = util.campo(form, 3, "Diária base (R$):")
        self.rotulo_extra = ttk.Label(form, text="Portas:")
        self.rotulo_extra.grid(row=4, column=0, sticky="w", pady=2)
        self.extra = ttk.Entry(form, width=40)
        self.extra.grid(row=4, column=1, sticky="ew", pady=2, padx=6)
        ttk.Button(form, text="Cadastrar veículo", command=self.cadastrar).grid(row=5, column=1, sticky="e", pady=6)

        cols = ("Tipo", "Placa", "Modelo", "Diária base", "Detalhe", "Disponível")
        frame, self.tree = util.tabela(self, cols, (90, 90, 150, 100, 100, 90))
        frame.pack(fill="both", expand=True, pady=(8, 0))

        sim = ttk.Frame(self)
        sim.pack(fill="x", pady=(8, 0))
        ttk.Label(sim, text="Simular valor do veículo selecionado para").pack(side="left")
        self.dias = ttk.Spinbox(sim, from_=1, to=365, width=5)
        self.dias.set(5)
        self.dias.pack(side="left", padx=4)
        ttk.Label(sim, text="dias").pack(side="left")
        ttk.Button(sim, text="Simular (polimorfismo)", command=self.simular).pack(side="left", padx=8)
        self.atualizar()

    def _trocar_tipo(self, _evento=None):
        self.rotulo_extra.config(text=TIPOS[self.tipo.get()][0])

    def cadastrar(self):
        try:
            classe = TIPOS[self.tipo.get()][1]
            veiculo = classe(self.placa.get(), self.modelo.get(),
                             util.numero(self.diaria.get()), int(util.numero(self.extra.get())))
            self.locadora.cadastrar_veiculo(veiculo)
            for e in (self.placa, self.modelo, self.diaria, self.extra):
                e.delete(0, "end")
            self.atualizar()
        except Exception as ex:
            util.erro(ex)

    def simular(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showinfo("Simulação", "Selecione um veículo na tabela.")
            return
        v = self.locadora.veiculos[self.tree.index(selecionado[0])]
        try:
            dias = int(self.dias.get())
        except ValueError:
            return util.erro(ValueError("Informe um número de dias válido."))
        messagebox.showinfo("Simulação",
                            f"{v}\n{dias} dia(s) = {util.dinheiro(v.calcular_valor(dias))}\n"
                            f"(cálculo executado pela classe {type(v).__name__})")

    def atualizar(self):
        util.preencher(self.tree, [
            (v.tipo(), v.placa, v.modelo, util.dinheiro(v.diaria_base), v.detalhe(),
             "Sim" if v.disponivel else "Não") for v in self.locadora.veiculos])
