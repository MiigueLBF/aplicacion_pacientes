"""Ventana principal de la aplicación"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from datetime import datetime
from src.esquemas import Paciente, Tension
from src.servicios import PacienteService, Database
from src.dependencias.settings import app_config
from .components import CustomButton, CustomLabelFrame, FormEntry, ComboBoxField, TreeViewFrame


class MainWindow:
    """Ventana principal de la aplicación"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(app_config.title)
        self.root.geometry(f"{app_config.window_width}x{app_config.window_height}")

        # A) OBTENER INSTANCIA
        self.db = Database.getInstance()

        # B) CONECTAR (Esto es lo que activa la base de datos)
        if not self.db.is_connected():
            self.db.connect() 

        # C) CREAR EL SERVICIO (DESPUÉS de conectar)
        # Si lo creas antes de conectar, el servicio falla al intentar pedir colecciones
        self.service = PacienteService()

        # D) CREAR LA INTERFAZ
        self._create_ui()

    
            
    def _create_ui(self):
        """Crear interfaz de usuario"""
        # Frame principal con pestañas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # --- CAMBIO DE ORDEN AQUÍ ---
        
        # 1. Creamos primero la pestaña de Tensiones (donde vive self.combo_pacientes)
        self.frame_tensiones = tk.Frame(self.notebook)
        self.notebook.add(self.frame_tensiones, text="Tensiones")
        self._create_tensiones_tab() 
        
        # 2. Luego la de Pacientes (que llamará a refrescar y encontrará el combo listo)
        self.frame_pacientes = tk.Frame(self.notebook)
        self.notebook.add(self.frame_pacientes, text="Pacientes")
        self._create_pacientes_tab()
        

    def _create_pacientes_tab(self):
        """Crear pestaña de gestión de pacientes"""
        # Frame superior: Formulario
        form_frame = CustomLabelFrame(self.frame_pacientes, "Información del Paciente")
        form_frame.pack(fill=tk.X, padx=10, pady=10)
        
        #self.entry_id = FormEntry(form_frame, "ID:")
        #self.entry_id.pack(fill=tk.X, pady=5)
        
        self.entry_nombre = FormEntry(form_frame, "Nombre:")
        self.entry_nombre.pack(fill=tk.X, pady=5)
        
        self.entry_apellido = FormEntry(form_frame, "Apellido:")
        self.entry_apellido.pack(fill=tk.X, pady=5)

        self.combo_genero = ComboBoxField(
            form_frame,
            "Género:",
            ["masculino", "femenino", "otro"]
        )
        self.combo_genero.pack(fill=tk.X, pady=5)
        
        self.entry_fecha = FormEntry(form_frame, "Fecha Nac (YYYY-MM-DD):")
        self.entry_fecha.pack(fill=tk.X, pady=5)
        
        # Botones de acción
        btn_frame = tk.Frame(form_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        CustomButton(btn_frame, "Agregar", self._agregar_paciente, color="#28a745").pack(
            side=tk.LEFT, padx=5
        )
        CustomButton(btn_frame, "Actualizar", self._actualizar_paciente, color="#ffc107").pack(
            side=tk.LEFT, padx=5
        )
        CustomButton(btn_frame, "Eliminar", self._eliminar_paciente, color="#dc3545").pack(
            side=tk.LEFT, padx=5
        )
        CustomButton(btn_frame, "Limpiar", self._limpiar_formulario, color="#6c757d").pack(
            side=tk.LEFT, padx=5
        )
        
        # Frame inferior: Tabla de pacientes
        table_frame = CustomLabelFrame(self.frame_pacientes, "Lista de Pacientes")
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.treeview_pacientes = TreeViewFrame(
            table_frame,
            ["Nombre", "Apellido", "Género", "Edad", "Fecha Nacimiento"]
        )
        self.treeview_pacientes.pack(fill=tk.BOTH, expand=True)
        self.treeview_pacientes.tree.bind("<Double-1>", self._on_paciente_selected)
        
        # Botón para refrescar
        CustomButton(
            table_frame,
            "Refrescar Lista",
            self._refrescar_pacientes,
            color="#007ACC"
        ).pack(pady=10)
        
        self._refrescar_pacientes()
    
    def _create_tensiones_tab(self):
        """Crear pestaña de tensiones"""
        # Frame superior: Seleccionar paciente
        select_frame = CustomLabelFrame(self.frame_tensiones, "Seleccionar Paciente")
        select_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.combo_pacientes = ComboBoxField(select_frame, "Paciente:", [])
        self.combo_pacientes.pack(fill=tk.X, pady=5)
        
        CustomButton(
            select_frame,
            "Ver Tensiones",
            self._mostrar_tensiones_paciente,
            color="#007ACC"
        ).pack(pady=5)
        
        # Frame para agregar tensión
        tension_frame = CustomLabelFrame(self.frame_tensiones, "Agregar Nueva Medición")
        tension_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.entry_sistolica = FormEntry(tension_frame, "Sistólica:")
        self.entry_sistolica.pack(fill=tk.X, pady=5)
        
        self.entry_diastolica = FormEntry(tension_frame, "Diastólica:")
        self.entry_diastolica.pack(fill=tk.X, pady=5)
        
        self.combo_metodo = ComboBoxField(
            tension_frame,
            "Método:",
            ["Oscillometry", "Auscultation - manual", "Auscultation - automatic"]
        )
        self.combo_metodo.pack(fill=tk.X, pady=5)
        
        self.combo_sitio = ComboBoxField(
            tension_frame,
            "Sitio:",
            ["Wrist right", "Wrist left", "Ankle left", "Ankle right"]
        )
        self.combo_sitio.pack(fill=tk.X, pady=5)
        
        CustomButton(
            tension_frame,
            "Registrar Tensión",
            self._agregar_tension,
            color="#28a745"
        ).pack(pady=10)
        
        # Frame para mostrar tensiones
        self.treeview_tensiones = TreeViewFrame(
            self.frame_tensiones,
            ["Fecha", "Sistólica", "Diastólica", "Valoración", "Estado"]
        )
        self.treeview_tensiones.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def _create_import_tab(self):
        """Crear pestaña de importación de datos"""
        frame = CustomLabelFrame(self.frame_import, "Importar Datos JSON")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        info_text = tk.Label(
            frame,
            text="Importar datos de pacientes y tensiones desde archivos JSON.",
            font=("Arial", 11),
            justify=tk.LEFT
        )
        info_text.pack(pady=20)
        
        CustomButton(
            frame,
            "Seleccionar Archivos JSON",
            self._import_json_files,
            color="#007ACC"
        ).pack(pady=20)
        
        # Area de log
        log_frame = tk.Frame(frame)
        log_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(log_frame, text="Log:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.text_log = tk.Text(log_frame, height=15, width=80, font=("Courier", 9))
        self.text_log.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = ttk.Scrollbar(self.text_log)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_log.config(yscrollcommand=scrollbar.set)
    
    # ============= EVENTOS PACIENTES =============
    
    def _agregar_paciente(self):
        """Agregar nuevo paciente"""
        try:
            if not all([
                #self.entry_id.get(),
                self.entry_nombre.get(),
                self.entry_apellido.get(),
                self.combo_genero.get(),
                self.entry_fecha.get()
            ]):
                messagebox.showwarning("Advertencia", "Completa todos los campos")
                return
            
            fecha = datetime.strptime(self.entry_fecha.get(), "%Y-%m-%d")
            
            paciente = Paciente(
                #id=self.entry_id.get(),
                nombre=self.entry_nombre.get(),
                apellido=self.entry_apellido.get(),
                género=self.combo_genero.get(),
                fechaNacimiento=fecha
            )
            
            if self.service.crear_paciente(paciente):
                messagebox.showinfo("Éxito", "Paciente agregado correctamente")
                self._limpiar_formulario()
                self._refrescar_pacientes()
            else:
                messagebox.showerror("Error", "No se pudo agregar el paciente")
        except ValueError:
            messagebox.showerror("Error", "Fecha inválida. Usa formato YYYY-MM-DD")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def _actualizar_paciente(self):
        """Actualizar datos de paciente"""
        try:
            #if not self.entry_id.get():
                #messagebox.showwarning("Advertencia", "Completa el ID del paciente")
                #return
            
            fecha = datetime.strptime(self.entry_fecha.get(), "%Y-%m-%d")
            
            paciente = Paciente(
                #id=self.entry_id.get(),
                nombre=self.entry_nombre.get(),
                apellido=self.entry_apellido.get(),
                género=self.combo_genero.get(),
                fechaNacimiento=fecha
            )
            
            if self.service.actualizar_paciente(paciente):
                messagebox.showinfo("Éxito", "Paciente actualizado correctamente")
                self._limpiar_formulario()
                self._refrescar_pacientes()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el paciente")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def _eliminar_paciente(self):
        """Eliminar paciente"""
        try:
            #if not self.entry_id.get():
             #   messagebox.showwarning("Advertencia", "Completa el ID del paciente")
              #  return
            
            #if messagebox.askyesno(
             #   "Confirmación",
              #  f"¿Eliminar paciente {self.entry_id.get()}? Esto también eliminará sus tensiones."
            #):
                if self.service.eliminar_paciente(self.entry_id.get()):
                    messagebox.showinfo("Éxito", "Paciente eliminado correctamente")
                    self._limpiar_formulario()
                    self._refrescar_pacientes()
                else:
                    messagebox.showerror("Error", "Paciente no encontrado")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def _limpiar_formulario(self):
        """Limpiar formulario"""
        #self.entry_id.clear()
        self.entry_nombre.clear()
        self.entry_apellido.clear()
        self.combo_genero.set("")
        self.entry_fecha.clear()
    
    def _refrescar_pacientes(self):
        """Refrescar tabla de pacientes"""
        self.treeview_pacientes.delete_all()
        pacientes = self.service.listar_pacientes()
        
        for p in pacientes:
            self.treeview_pacientes.insert([
                #p.id,
                p.nombre,
                p.apellido,
                p.género,
                p.edad(),
                p.fechaNacimiento.strftime("%Y-%m-%d")
            ])

        # 2. LA PARTE QUE FALTA: Actualizar el desplegable de la otra pestaña
        if hasattr(self, 'combo_pacientes'):
        # Creamos una lista de strings con el ID o el Nombre (o ambos)
            nombres_pacientes = [f"{p.nombre}" for p in pacientes]
        
        # Le pasamos la lista al widget de Tkinter
            self.combo_pacientes.combo.config(values=nombres_pacientes)
        
        # Opcional: Seleccionar el primero por defecto si hay alguno
            if nombres_pacientes:
                self.combo_pacientes.combo.current(0)
        
        # Actualizar combo de pacientes
        #ids_pacientes = [p.id for p in pacientes]
        #self.combo_pacientes.combo.config(values=ids_pacientes)
    
    def _on_paciente_selected(self, event):
        """Evento cuando se selecciona un paciente en la tabla"""
        selection = self.treeview_pacientes.get_selection()
        if selection:
            paciente = self.service.obtener_paciente(selection[0])
            if paciente:
                #self.entry_id.set(paciente.id)
                self.entry_nombre.set(paciente.nombre)
                self.entry_apellido.set(paciente.apellido)
                self.combo_genero.set(paciente.género)
                self.entry_fecha.set(paciente.fechaNacimiento.strftime("%Y-%m-%d"))
    
    # ============= EVENTOS TENSIONES =============
    
    def _mostrar_tensiones_paciente(self):
        """Mostrar tensiones del paciente seleccionado"""
        # 1. Obtenemos el texto completo del combo (ej: "65f... - Ana")
        seleccion = self.combo_pacientes.get()
        
        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona un paciente")
            return

        # 2. Extraemos solo el ID. 
        # split(" - ")[0] toma lo que está ANTES del guion.
        paciente_id_limpio = seleccion.split(" - ")[0].strip()

        # DIAGNÓSTICO: Mira la terminal de VS Code al pulsar el botón
        print(f"DEBUG: Buscando tensiones para el ID -> '{paciente_id_limpio}'")

        # 3. Limpiamos la tabla antes de cargar nuevos datos
        self.treeview_tensiones.delete_all()
        
        # 4. Llamamos al servicio con el ID limpio
        tensiones = self.service.obtener_tensiones_paciente(paciente_id_limpio)
        
        if not tensiones:
            print("DEBUG: No se encontraron tensiones para este ID en la base de datos.")

        for t in tensiones:
            self.treeview_tensiones.insert([
                t.fecha.strftime("%Y-%m-%d %H:%M") if hasattr(t.fecha, 'strftime') else t.fecha,
                t.sistolica,
                t.diastolica,
                t.valoracion,
                t.estado
            ])
    
    def _agregar_tension(self):
        """Agregar nueva medición de tensión"""
        try:
            paciente_id = self.combo_pacientes.get()
            if not paciente_id:
                messagebox.showwarning("Advertencia", "Selecciona un paciente")
                return
            
            if not all([
                self.entry_sistolica.get(),
                self.entry_diastolica.get(),
                self.combo_metodo.get(),
                self.combo_sitio.get()
            ]):
                messagebox.showwarning("Advertencia", "Completa todos los campos")
                return
            
            sistolica = int(self.entry_sistolica.get())
            diastolica = int(self.entry_diastolica.get())
            
            # Determinarevaluación
            if sistolica < 120 and diastolica < 80:
                valoracion = "Normal"
                en_rango = True
            else:
                valoracion = "Elevada"
                en_rango = False
            
            tension = Tension(
                idPaciente=paciente_id,
                sistolica=sistolica,
                diastolica=diastolica,
                metodo=self.combo_metodo.get(),
                sitio=self.combo_sitio.get(),
                brazalete="Adult standard",
                dispositivo="Home oscillometric device",
                estado="final",
                fecha=datetime.now(),
                valoracion=valoracion,
                valorEnRango=en_rango
            )
            
            if self.service.agregar_tension(tension):
                messagebox.showinfo("Éxito", "Tensión registrada correctamente")
                self.entry_sistolica.clear()
                self.entry_diastolica.clear()
                self._mostrar_tensiones_paciente()
            else:
                messagebox.showerror("Error", "No se pudo registrar la tensión")
        except ValueError:
            messagebox.showerror("Error", "Valores de tensión deben ser números")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    # ============= EVENTOS IMPORTAR =============
    
    def _log(self, message):
        """Agregar mensaje al log"""
        self.text_log.insert(tk.END, message + "\n")
        self.text_log.see(tk.END)
        self.root.update()
