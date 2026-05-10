# Sistema de Gestión de Pacientes

Aplicación desktop con **tkinter** y **MongoDB** para gestionar pacientes (alta, baja, actualización) y registrar mediciones de tensión arterial.

## 📁 Estructura de Carpetas

```
APP/
├── main.py                 # Punto de entrada de la aplicación
├── requirements.txt        # Dependencias Python
├── .env.example           # Plantilla de configuración
├── config/
│   └── settings.py        # Configuración global
├── models/
│   ├── __init__.py
│   ├── paciente.py        # Modelo de Paciente
│   └── tension.py         # Modelo de Medición de Tensión
├── services/
│   ├── __init__.py
│   ├── database.py        # Conexión a MongoDB
│   └── paciente_service.py # CRUD de pacientes
├── ui/
│   ├── __init__.py
│   ├── components.py      # Componentes UI reutilizables
│   └── main_window.py     # Ventana principal
└── data/
    ├── pacientes.json     # Datos de pacientes
    └── tensiones.json     # Datos de tensiones
```

## 🔧 Requisitos

- Python 3.8+
- MongoDB 4.4+
- pip

## 📦 Instalación

1. **Clonar/Descargar el proyecto**

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar MongoDB:**
```bash
# Crear archivo .env
cp .env.example .env
# Editar .env si es necesario (por defecto: mongodb://localhost:27017)
```

4. **Asegurar que MongoDB esté corriendo:**
```bash
mongod
```

## 🚀 Uso

```bash
python main.py
```

## ✨ Características

### 📋 Pestaña Pacientes
- ✅ **Agregar pacientes** - Crear nuevo registro
- ✅ **Actualizar datos** - Modificar información existente
- ✅ **Eliminar pacientes** - Eliminar con confirmación
- ✅ **Listar todos** - Tabla con todos los pacientes
- ✅ **Ver detalles** - Click doble para cargar en formulario

### 🩺 Pestaña Tensiones
- ✅ **Registrar mediciones** - Nueva tensión arterial
- ✅ **Historial** - Ver todas las mediciones por paciente
- ✅ **Evaluación automática** - Clasificación de normalidad

### 📊 Pestaña Importar Datos
- ✅ **Cargar JSON** - Importar pacientes y tensiones desde archivos
- ✅ **Log en vivo** - Ver progreso de importación

## 🗄️ Estructura de Base de Datos

### Colección: `pacientes`
```json
{
  "_id": ObjectId,
  "id": "pac0001",
  "nombre": "Carlos Méndez",
  "género": "masculino",
  "fechaNacimiento": ISODate("1982-01-15T00:00:00Z")
}
```

### Colección: `tensiones`
```json
{
  "_id": ObjectId,
  "idPaciente": "pac0001",
  "sistolica": 158,
  "diastolica": 98,
  "metodo": "Auscultation - automatic",
  "sitio": "Wrist right",
  "brazalete": "Adult standard",
  "dispositivo": "Ambulatory oscillometric device",
  "estado": "final",
  "fecha": ISODate("2026-01-10T09:15:00Z"),
  "valoracion": "Hipertensión Etapa 2",
  "valorEnRango": false
}
```

## 🎨 Interfaz

La aplicación utiliza:
- **Tkinter** para la interfaz gráfica
- **ttk.Notebook** para pestañas tabuladas
- **ttk.Treeview** para tablas de datos
- Botones con colores distintivos para cada acción

## ⚙️ Configuración Avanzada

Editar `config/settings.py` para personalizar:
- URL de conexión a MongoDB
- Nombre de la base de datos
- Nombre de las colecciones
- Dimensiones y tema de la aplicación

## 🐛 Solución de Problemas

**Error: "No se puede conectar a MongoDB"**
- Verificar que MongoDB esté corriendo: `mongod`
- Verificar la URL en `.env` o `config/settings.py`

**Error: "Paciente ya existe"**
- No se pueden crear dos pacientes con el mismo ID
- Cambiar el ID o usar actualizar

**Error de importación JSON**
- Verificar que los archivos estén en formato JSON válido
- Verificar que los campos coincidan con los esperados

## 📝 Notas de Desarrollo

- Arquitectura MVC separada en capas
- Patrón Singleton para la conexión a BD
- Validación de datos de entrada
- Manejo robusto de excepciones
- Código comentado y documentado

## 👨‍💻 Autor

Sistema desarrollado como proyecto de CGIS - 2º Cuatrimestre

## 📄 Licencia

Este proyecto es de uso educativo.
