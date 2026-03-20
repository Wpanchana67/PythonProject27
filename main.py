import tkinter as tk
from servicios.visita_servicio import VisitanteServicio
from ui.app_tkinter import AppVisitas

if __name__ == "__main__":
    root = tk.Tk()

    # Instanciamos el servicio (el cerebro)
    servicio = VisitanteServicio()

    # Inyectamos el servicio en la UI
    app = AppVisitas(root, servicio)

    root.mainloop()