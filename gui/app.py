import tkinter as tk
from tkinter import ttk

from gui.aba_clientes import AbaClientes
from gui.aba_locacoes import AbaLocacoes
from gui.aba_veiculos import AbaVeiculos


class App(tk.Tk):
    def __init__(self, locadora):
        super().__init__()
        self.title("Locadora de Veículos")
        self.geometry("900x580")
        self.minsize(760, 500)

        # O Notebook é criado primeiro e as abas são filhas dele
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)

        self.abas = [AbaClientes(notebook, locadora),
                     AbaVeiculos(notebook, locadora),
                     AbaLocacoes(notebook, locadora)]
        for aba, titulo in zip(self.abas, ("Clientes", "Veículos", "Locações")):
            notebook.add(aba, text=titulo)

        # mantém as telas sincronizadas ao trocar de aba
        notebook.bind("<<NotebookTabChanged>>", lambda _e: [a.atualizar() for a in self.abas])