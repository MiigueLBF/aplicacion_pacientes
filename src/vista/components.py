"""UI Components - Modernizado"""
import tkinter as tk
from tkinter import ttk

class CustomButton(tk.Button):
    """Botón personalizado estilo plano (Flat Design)"""
    def __init__(self, parent, text, command, color="#007ACC", **kwargs):
        super().__init__(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            activebackground="#005A9E",
            activeforeground="white",
            padx=20,
            pady=5,
            cursor="hand2",
            **kwargs
        )
        # Efecto hover: oscurece el botón al pasar el ratón
        self._color = color
        self.bind("<Enter>", lambda e: self.config(bg=self._darken(color)))
        self.bind("<Leave>", lambda e: self.config(bg=self._color))

    def _darken(self, hex_color: str) -> str:
        """Devuelve una versión más oscura del color hex dado"""
        hex_color = hex_color.lstrip("#")
        r, g, b = (int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        r, g, b = max(0, r - 30), max(0, g - 30), max(0, b - 30)
        return f"#{r:02x}{g:02x}{b:02x}"

class CustomLabelFrame(tk.LabelFrame):
    """Marco con etiqueta estilizado"""
    def __init__(self, parent, text, **kwargs):
        super().__init__(
            parent,
            text=text,
            font=("Segoe UI", 11, "bold"),
            fg="#333333",
            padx=15,
            pady=15,
            relief="groove", # Borde más sutil
            borderwidth=1,
            **kwargs
        )

class FormEntry(tk.Frame):
    """Widget de entrada con etiqueta y fuente moderna"""
    def __init__(self, parent, label_text, **kwargs):
        super().__init__(parent, bg=parent.cget("bg")) # Mantiene el color de fondo
        
        self.label = tk.Label(
            self,
            text=label_text,
            font=("Segoe UI", 10),
            width=18,           # Un poco más ancho para que no se corten los textos
            anchor="w",
            bg=parent.cget("bg")
        )
        self.label.pack(side=tk.LEFT, padx=5)
        
        self.entry = tk.Entry(
            self,
            font=("Segoe UI", 10),
            relief="solid",     # Borde fino y moderno
            borderwidth=1,
            width=35,
            **kwargs
        )
        self.entry.pack(side=tk.LEFT, padx=5, ipady=3) # ipady da altura interna
    
    def get(self):
        return self.entry.get()
    
    def set(self, value):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(value))
    
    def clear(self):
        self.entry.delete(0, tk.END)

class ComboBoxField(tk.Frame):
    """Widget ComboBox moderno"""
    def __init__(self, parent, label_text, values, **kwargs):
        super().__init__(parent, bg=parent.cget("bg"))
        
        self.label = tk.Label(
            self,
            text=label_text,
            font=("Segoe UI", 10),
            width=18,
            anchor="w",
            bg=parent.cget("bg")
        )
        self.label.pack(side=tk.LEFT, padx=5)
        
        self.combo = ttk.Combobox(
            self,
            values=values,
            font=("Segoe UI", 10),
            width=33,
            state="readonly",
            **kwargs
        )
        self.combo.pack(side=tk.LEFT, padx=5)
    
    def get(self):
        return self.combo.get()
    
    def set(self, value):
        self.combo.set(value)

class TreeViewFrame(tk.Frame):
    """Frame con TreeView moderno (filas altas y fuente limpia)"""
    def __init__(self, parent, columns, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Configurar el estilo del Treeview nativo
        style = ttk.Style()
        style.configure("Treeview", 
                        font=("Segoe UI", 10),
                        rowheight=30,      # Filas con más aire
                        relief="flat")
        style.configure("Treeview.Heading", 
                        font=("Segoe UI", 10, "bold"))
        
        self.tree = ttk.Treeview(
            self,
            columns=columns,
            height=12,
            show="headings"
        )
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        
        # Scrollbar moderna
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def insert(self, values):
        return self.tree.insert("", "end", values=values)
    
    def delete_all(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
    
    def get_selection(self):
        selection = self.tree.selection()
        if selection:
            return self.tree.item(selection[0])['values']
        return None