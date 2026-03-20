import tkinter as tk
from tkinter import ttk, messagebox
from modelos.visitante import Visitante

class AppVisitas:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Registro de Visitantes")

        # --- Formulario ---
        tk.Label(root, text="Cédula:").grid(row=0, column=0)
        self.txt_cedula = tk.Entry(root)
        self.txt_cedula.grid(row=0, column=1)

        tk.Label(root, text="Nombre:").grid(row=1, column=0)
        self.txt_nombre = tk.Entry(root)
        self.txt_nombre.grid(row=1, column=1)

        tk.Label(root, text="Motivo:").grid(row=2, column=0)
        self.txt_motivo = tk.Entry(root)
        self.txt_motivo.grid(row=2, column=1)

        # --- Botones ---
        btn_registrar = tk.Button(root, text="Registrar", command=self.registrar)
        btn_registrar.grid(row=3, column=0)

        btn_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar)
        btn_eliminar.grid(row=3, column=1)

        btn_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar_campos)
        btn_limpiar.grid(row=3, column=2)

        # --- Tabla (Treeview) ---
        self.tabla = ttk.Treeview(root, columns=("Cédula", "Nombre", "Motivo"), show='headings')
        self.tabla.heading("Cédula", text="Cédula")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Motivo", text="Motivo")
        self.tabla.grid(row=4, column=0, columnspan=3)

    def registrar(self):
        c, n, m = self.txt_cedula.get(), self.txt_nombre.get(), self.txt_motivo.get()
        if c and n and m:
            nuevo = Visitante(c, n, m)
            self.servicio.registrar_visitante(nuevo)
            messagebox.showinfo("Éxito", "Visitante registrado")
            self.actualizar_tabla()
            self.limpiar_campos()
        else:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")

    def eliminar(self):
        item_seleccionado = self.tabla.selection()
        if item_seleccionado:
            cedula = self.tabla.item(item_seleccionado)['values'][0]
            self.servicio.eliminar_visitante(str(cedula))
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", "Registro eliminado")
        else:
            messagebox.showwarning("Error", "Seleccione un registro para eliminar")

    def actualizar_tabla(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)
        for v in self.servicio.obtener_todos():
            self.tabla.insert("", tk.END, values=(v.cedula, v.nombre, v.motivo))

    def limpiar_campos(self):
        self.txt_cedula.delete(0, tk.END)
        self.txt_nombre.delete(0, tk.END)
        self.txt_motivo.delete(0, tk.END)