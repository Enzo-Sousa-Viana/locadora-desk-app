import tkinter as tk
from tkinter import ttk, messagebox


def tabela(pai, colunas, larguras=None):
    """Cria uma Treeview com barra de rolagem."""
    frame = ttk.Frame(pai)
    tree = ttk.Treeview(frame, columns=colunas, show="headings", height=10)
    for i, col in enumerate(colunas):
        tree.heading(col, text=col)
        tree.column(col, width=(larguras[i] if larguras else 120), anchor="w")
    barra = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=barra.set)
    tree.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    return frame, tree


def preencher(tree, linhas):
    tree.delete(*tree.get_children())
    for linha in linhas:
        tree.insert("", "end", values=linha)


def numero(texto: str) -> float:
    return float(texto.strip().replace(",", "."))


def dinheiro(valor: float) -> str:
    return f"R$ {valor:.2f}"


def erro(excecao: Exception):
    if isinstance(excecao, ValueError) and "could not convert" in str(excecao):
        msg = "Preencha os campos numéricos corretamente."
    else:
        msg = str(excecao)
    messagebox.showerror("Erro", msg)


def campo(form, linha, rotulo):
    ttk.Label(form, text=rotulo).grid(row=linha, column=0, sticky="w", pady=2)
    entrada = ttk.Entry(form, width=40)
    entrada.grid(row=linha, column=1, sticky="ew", pady=2, padx=6)
    return entrada
