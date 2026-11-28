from gui.app import App
from servico.locadora import Locadora

if __name__ == "__main__":
    locadora = Locadora()
    locadora.carregar_dados_exemplo() 
    App(locadora).mainloop()
