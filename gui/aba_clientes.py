from tkinter import ttk

from gui import util
from modelo.cliente import Cliente


class AbaClientes(ttk.Frame):
    def __init__(self, pai, locadora):
        super().__init__(pai, padding=10)
        self.locadora = locadora

        form = ttk.Frame(self)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)
        self.nome = util.campo(form, 0, "Nome:")
        self.cpf = util.campo(form, 1, "CPF (11 dígitos):")
        self.telefone = util.campo(form, 2, "Telefone:")
        self.rua = util.campo(form, 3, "Rua:")
        self.cidade = util.campo(form, 4, "Cidade:")
        ttk.Button(form, text="Cadastrar cliente", command=self.cadastrar).grid(row=5, column=1, sticky="e", pady=6)

        frame, self.tree = util.tabela(self, ("Nome", "CPF", "Telefone", "Endereço"), (200, 110, 130, 250))
        frame.pack(fill="both", expand=True, pady=(8, 0))
        self.atualizar()

    def cadastrar(self):
        try:
            self.locadora.cadastrar_cliente(Cliente(
                self.nome.get(), self.cpf.get().strip(), self.telefone.get(),
                self.rua.get(), self.cidade.get()))
            for e in (self.nome, self.cpf, self.telefone, self.rua, self.cidade):
                e.delete(0, "end")
            self.atualizar()
        except Exception as ex:
            util.erro(ex)

    def atualizar(self):
        util.preencher(self.tree, [(c.nome, c.cpf, c.telefone, str(c.endereco))
                                   for c in self.locadora.clientes])
