# main.py
import tkinter as tk
from tkinter import ttk
from db import init_db
from views.clientes_view import ClientesFrame
from views.pedidos_view import PedidosListFrame

def main():
    init_db()
    root = tk.Tk()
    root.title("Tk Clientes & Pedidos")
    root.geometry("900x600")

    nb = ttk.Notebook(root)
    nb.pack(fill="both", expand=True)

    clientes_tab = ClientesFrame(nb)
    pedidos_tab = PedidosListFrame(nb)

    nb.add(clientes_tab, text="Clientes")
    nb.add(pedidos_tab, text="Pedidos")

    root.mainloop()

if __name__ == "__main__":
    main()
