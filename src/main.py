"""
Aplicación de Gestión de Pacientes
Sistema para dar de alta, baja y gestionar pacientes con MongoDB y tkinter
"""
import tkinter as tk
from tkinter import ttk
import sys
from pathlib import Path

# Agregar proyecto a path
sys.path.insert(0, str(Path(__file__).parent))

from src.vista import MainWindow


def main():
    """Función principal"""

    style = ttk.Style()
    style.theme_use('clam') # Cambia el look gris cuadrado por uno más plano
    
    # Colores profesionales (Paleta Minimalista)
    style.configure("TNotebook", background="#f0f0f0")
    style.configure("TFrame", background="#f0f0f0")
    style.configure("TLabel", background="#f0f0f0", font=("Segoe UI", 10))


    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
