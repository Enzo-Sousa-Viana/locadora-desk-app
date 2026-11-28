import tkinter as tk
from tkinter import ttk, messagebox

from gui import util

ADICIONAIS = (("Seguro", 30.0), ("GPS", 15.0), ("Cadeirinha", 20.0))


class AbaLocacoes(ttk.Frame):
    def __init__(self, pai, locadora):
        super().__init__(pai, padding=10)
        self.locadora = locadora
        self._clientes = []
        self._veiculos = []

        form = ttk.Frame(self)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)
        ttk.Label(form, text="Cliente:").grid(row=0, column=0, sticky="w")
        self.cmb_cliente = ttk.Combobox(form, state="readonly")
        self.cmb_cliente.grid(row=0, column=1, sticky="ew", pady=2, padx=6)
        ttk.Label(form, text="Veículo disponível:").grid(row=1, column=0, sticky="w")
        self.cmb_veiculo = ttk.Combobox(form, state="readonly")
        self.cmb_veiculo.grid(row=1, column=1, sticky="ew", pady=2, padx=6)
        ttk.Label(form, text="Dias:").grid(row=2, column=0, sticky="w")
        self.dias = ttk.Spinbox(form, from_=1, to=365, width=8)
        self.dias.set(1)
        self.dias.grid(row=2, column=1, sticky="w", pady=2, padx=6)

        ttk.Label(form, text="Adicionais:").grid(row=3, column=0, sticky="w")
        box = ttk.Frame(form)
        box.grid(row=3, column=1, sticky="w", padx=6)
        self.marcados = {}
        for nome, valor in ADICIONAIS:
            var = tk.BooleanVar()
            self.marcados[nome] = var
            ttk.Checkbutton(box, text=f"{nome} (R$ {valor:.2f})", variable=var).pack(side="left", padx=4)
        ttk.Button(form, text="Registrar locação", command=self.alugar).grid(row=4, column=1, sticky="e", pady=6)

        cols = ("Nº", "Cliente", "Veículo", "Dias", "Adicionais", "Total", "Situação")
        frame, self.tree = util.tabela(self, cols, (40, 150, 200, 50, 130, 90, 90))
        frame.pack(fill="both", expand=True, pady=(8, 0))

        dev = ttk.Frame(self)
        dev.pack(fill="x", pady=(8, 0))
        ttk.Label(dev, text="Dias de atraso:").pack(side="left")
        self.atraso = ttk.Spinbox(dev, from_=0, to=365, width=5)
        self.atraso.set(0)
        self.atraso.pack(side="left", padx=4)
        ttk.Button(dev, text="Devolver locação selecionada", command=self.devolver).pack(side="left", padx=8)
        self.atualizar()

    def alugar(self):
        try:
            ic, iv = self.cmb_cliente.current(), self.cmb_veiculo.current()
            cliente = self._clientes[ic] if ic >= 0 else None
            veiculo = self._veiculos[iv] if iv >= 0 else None
            extras = [(n, v) for n, v in ADICIONAIS if self.marcados[n].get()]
            l = self.locadora.alugar(cliente, veiculo, int(self.dias.get()), extras)
            messagebox.showinfo("Locação", f"Locação #{l.id} registrada. Total: {util.dinheiro(l.total())}")
            for var in self.marcados.values():
                var.set(False)
            self.atualizar()
        except Exception as ex:
            util.erro(ex)

    def devolver(self):
        try:
            selecionado = self.tree.selection()
            if not selecionado:
                raise ValueError("Selecione uma locação na tabela.")
            locacao = self.locadora.locacoes[self.tree.index(selecionado[0])]
            recibo = self.locadora.devolver(locacao, int(self.atraso.get()))
            messagebox.showinfo("Recibo", recibo)
            self.atraso.set(0)
            self.atualizar()
        except Exception as ex:
            util.erro(ex)

    def atualizar(self):
        self._clientes = list(self.locadora.clientes)
        self._veiculos = self.locadora.veiculos_disponiveis()
        self.cmb_cliente["values"] = [str(c) for c in self._clientes]
        self.cmb_veiculo["values"] = [str(v) for v in self._veiculos]
        self.cmb_cliente.set("")
        self.cmb_veiculo.set("")
        util.preencher(self.tree, [
            (l.id, l.cliente.nome, str(l.veiculo), l.dias,
             ", ".join(a.descricao for a in l.adicionais), util.dinheiro(l.total()),
             "Ativa" if l.ativa else "Encerrada") for l in self.locadora.locacoes])
