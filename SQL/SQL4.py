import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox


# ==================================================
# 1. CLASE ESTUDIANTE
# ==================================================

class Estudiante:
    def __init__(self, nombre, apellido, edad, dni, turno):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.dni = dni
        self.turno = turno

    def mostrar_datos(self):
        return (
            f"{self.nombre} {self.apellido} | "
            f"Edad: {self.edad} | DNI: {self.dni} | "
            f"Turno: {self.turno}"
        )


# ==================================================
# 2. BASE DE DATOS
# ==================================================

conexion = sqlite3.connect("Escuela_datos.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellido TEXT NOT NULL,
        edad INTEGER NOT NULL,
        dni TEXT NOT NULL UNIQUE,
        turno TEXT NOT NULL
    )
""")

conexion.commit()


# ==================================================
# 3. VENTANA PRINCIPAL
# ==================================================

ventana = tk.Tk()
ventana.title("EduGestion | Sistema Escolar")
ventana.geometry("1100x760")
ventana.minsize(900, 650)
ventana.configure(bg="#F1F5F9")

# Paleta de colores
AZUL_OSCURO = "#172554"
AZUL = "#2563EB"
CELESTE = "#DBEAFE"
BLANCO = "#FFFFFF"
FONDO = "#F1F5F9"
TEXTO = "#1E293B"
GRIS = "#64748B"
VERDE = "#15803D"
ROJO = "#DC2626"
NARANJA = "#C2410C"


# ==================================================
# 4. ESTILOS
# ==================================================

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Treeview",
    background=BLANCO,
    foreground=TEXTO,
    rowheight=34,
    fieldbackground=BLANCO,
    font=("Segoe UI", 10)
)

estilo.configure(
    "Treeview.Heading",
    background=AZUL_OSCURO,
    foreground=BLANCO,
    font=("Segoe UI", 10, "bold"),
    padding=10
)

estilo.map(
    "Treeview",
    background=[("selected", AZUL)],
    foreground=[("selected", BLANCO)]
)

estilo.configure(
    "TCombobox",
    padding=7,
    font=("Segoe UI", 10)
)


# ==================================================
# 5. ENCABEZADO
# ==================================================

encabezado = tk.Frame(ventana, bg=AZUL_OSCURO, height=105)
encabezado.pack(fill="x")
encabezado.pack_propagate(False)

tk.Label(
    encabezado,
    text="🎓  EduGestion",
    font=("Segoe UI", 25, "bold"),
    bg=AZUL_OSCURO,
    fg=BLANCO
).pack(anchor="w", padx=30, pady=(17, 0))

tk.Label(
    encabezado,
    text="SISTEMA DE ADMINISTRACIoN DE ESTUDIANTES",
    font=("Segoe UI", 10),
    bg=AZUL_OSCURO,
    fg="#BFDBFE"
).pack(anchor="w", padx=34, pady=(2, 10))


# ==================================================
# 6. CONTENEDOR PRINCIPAL
# ==================================================

principal = tk.Frame(ventana, bg=FONDO)
principal.pack(fill="both", expand=True, padx=25, pady=20)

# Título de seccion
tk.Label(
    principal,
    text="Gestion de alumnos",
    font=("Segoe UI", 19, "bold"),
    bg=FONDO,
    fg=TEXTO
).pack(anchor="w")

tk.Label(
    principal,
    text="Registrá, consultá y administrá los expedientes escolares.",
    font=("Segoe UI", 10),
    bg=FONDO,
    fg=GRIS
).pack(anchor="w", pady=(3, 15))


# ==================================================
# 7. FORMULARIO
# ==================================================

panel_formulario = tk.Frame(
    principal,
    bg=BLANCO,
    highlightbackground="#E2E8F0",
    highlightthickness=1
)
panel_formulario.pack(fill="x", pady=(0, 15))

tk.Label(
    panel_formulario,
    text="  DATOS DEL ESTUDIANTE",
    font=("Segoe UI", 11, "bold"),
    bg=BLANCO,
    fg=AZUL_OSCURO
).pack(anchor="w", padx=12, pady=(12, 8))

formulario = tk.Frame(panel_formulario, bg=BLANCO)
formulario.pack(fill="x", padx=15, pady=(0, 15))

for columna in range(5):
    formulario.columnconfigure(columna, weight=1)


def crear_campo(texto, columna, tipo="entrada"):
    tk.Label(
        formulario,
        text=texto,
        font=("Segoe UI", 10, "bold"),
        bg=BLANCO,
        fg=TEXTO
    ).grid(row=0, column=columna, sticky="w", padx=6, pady=(0, 6))

    if tipo == "turno":
        campo = ttk.Combobox(
            formulario,
            values=("Mañana", "Tarde", "Noche"),
            state="readonly",
            font=("Segoe UI", 10)
        )
    else:
        campo = tk.Entry(
            formulario,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1,
            highlightthickness=0
        )

    campo.grid(
        row=1,
        column=columna,
        sticky="ew",
        padx=6,
        ipady=7
    )

    return campo


entrada_nombre = crear_campo("Nombre", 0)
entrada_apellido = crear_campo("Apellido", 1)
entrada_edad = crear_campo("Edad", 2)
entrada_dni = crear_campo("DNI", 3)
entrada_turno = crear_campo("Turno", 4, "turno")


# ==================================================
# 8. MENSAJES DE ESTADO
# ==================================================

texto_estado = tk.StringVar(value="Sistema listo para trabajar.")

etiqueta_estado = tk.Label(
    principal,
    textvariable=texto_estado,
    font=("Segoe UI", 10),
    bg=FONDO,
    fg=GRIS,
    anchor="w"
)
etiqueta_estado.pack(fill="x", pady=(0, 10))


def mostrar_estado(mensaje, color=GRIS):
    texto_estado.set(mensaje)
    etiqueta_estado.config(fg=color)


# ==================================================
# 9. FUNCIONES AUXILIARES
# ==================================================

def obtener_datos():
    nombre = entrada_nombre.get().strip()
    apellido = entrada_apellido.get().strip()
    edad_texto = entrada_edad.get().strip()
    dni = entrada_dni.get().strip()
    turno = entrada_turno.get().strip()

    if not all((nombre, apellido, edad_texto, dni, turno)):
        messagebox.showwarning(
            "Campos incompletos",
            "Completá todos los campos del formulario."
        )
        return None

    try:
        edad = int(edad_texto)

        if edad < 1 or edad > 120:
            raise ValueError

        if not dni.isdigit():
            messagebox.showwarning(
                "DNI inválido",
                "El DNI debe contener solamente números."
            )
            return None

        if len(dni) < 7 or len(dni) > 9:
            messagebox.showwarning(
                "DNI inválido",
                "Ingresá un DNI de entre 7 y 9 dígitos."
            )
            return None

    except ValueError:
        messagebox.showwarning(
            "Edad inválida",
            "La edad debe ser un número entre 1 y 120."
        )
        return None

    return nombre, apellido, edad, dni, turno


def limpiar_formulario():
    for campo in (
        entrada_nombre,
        entrada_apellido,
        entrada_edad,
        entrada_dni
    ):
        campo.delete(0, tk.END)

    entrada_turno.set("")


def obtener_seleccion():
    seleccion = tabla.selection()

    if not seleccion:
        messagebox.showwarning(
            "Sin seleccion",
            "Seleccioná un alumno de la tabla primero."
        )
        return None

    return tabla.item(seleccion[0], "values")


# ==================================================
# 10. MOSTRAR EXPEDIENTES
# ==================================================

def mostrar_expedientes():
    for elemento in tabla.get_children():
        tabla.delete(elemento)

    cursor.execute("""
        SELECT id, nombre, apellido, edad, dni, turno
        FROM usuarios
        ORDER BY apellido, nombre
    """)

    alumnos = cursor.fetchall()

    for alumno in alumnos:
        tabla.insert("", tk.END, values=alumno)

    total = len(alumnos)
    texto_total.set(f"Total de estudiantes: {total}")

    if total:
        mostrar_estado(
            f"Se cargaron {total} expedientes correctamente.",
            VERDE
        )
    else:
        mostrar_estado("Todavía no hay alumnos registrados.", GRIS)


# ==================================================
# 11. CREAR EXPEDIENTE
# ==================================================

def crear_expediente():
    datos = obtener_datos()

    if datos is None:
        return

    nombre, apellido, edad, dni, turno = datos

    try:
        cursor.execute("""
            INSERT INTO usuarios
                (nombre, apellido, edad, dni, turno)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, apellido, edad, dni, turno))

        conexion.commit()

        mostrar_expedientes()
        limpiar_formulario()

        mostrar_estado(
            f"Alumno agregado: {nombre} {apellido}.",
            VERDE
        )

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "DNI duplicado",
            "Ya existe un estudiante registrado con ese DNI."
        )


# ==================================================
# 12. CARGAR ALUMNO SELECCIONADO
# ==================================================

def seleccionar_alumno(event=None):
    alumno = obtener_seleccion_silenciosa()

    if alumno is None:
        return

    limpiar_formulario()

    entrada_nombre.insert(0, alumno[1])
    entrada_apellido.insert(0, alumno[2])
    entrada_edad.insert(0, alumno[3])
    entrada_dni.insert(0, alumno[4])
    entrada_turno.set(alumno[5])

    mostrar_estado(
        f"Editando expediente de {alumno[1]} {alumno[2]}.",
        AZUL
    )


def obtener_seleccion_silenciosa():
    seleccion = tabla.selection()

    if not seleccion:
        return None

    return tabla.item(seleccion[0], "values")


# ==================================================
# 13. MODIFICAR EXPEDIENTE
# ==================================================

def modificar_expediente():
    alumno = obtener_seleccion()

    if alumno is None:
        return

    datos = obtener_datos()

    if datos is None:
        return

    nombre, apellido, edad, dni, turno = datos
    id_alumno = alumno[0]

    try:
        cursor.execute("""
            UPDATE usuarios
            SET nombre = ?,
                apellido = ?,
                edad = ?,
                dni = ?,
                turno = ?
            WHERE id = ?
        """, (
            nombre, apellido, edad, dni, turno, id_alumno
        ))

        conexion.commit()

        mostrar_expedientes()
        limpiar_formulario()

        mostrar_estado(
            f"Expediente de {nombre} actualizado correctamente.",
            VERDE
        )

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "DNI duplicado",
            "Otro alumno ya está registrado con ese DNI."
        )


# ==================================================
# 14. ELIMINAR EXPEDIENTE
# ==================================================

def eliminar_expediente():
    alumno = obtener_seleccion()

    if alumno is None:
        return

    confirmar = messagebox.askyesno(
        "Confirmar eliminacion",
        f"¿Eliminar el expediente de {alumno[1]} {alumno[2]}?"
    )

    if not confirmar:
        return

    cursor.execute(
        "DELETE FROM usuarios WHERE id = ?",
        (alumno[0],)
    )

    conexion.commit()

    mostrar_expedientes()
    limpiar_formulario()

    mostrar_estado("Expediente eliminado correctamente.", ROJO)


# ==================================================
# 15. VACIAR EXPEDIENTES
# ==================================================

def vaciar_expedientes():
    confirmar = messagebox.askyesno(
        "Vaciar expedientes",
        "¿Querés eliminar TODOS los alumnos registrados?\n\n"
        "Esta accion no se puede deshacer."
    )

    if not confirmar:
        return

    cursor.execute("DELETE FROM usuarios")
    conexion.commit()

    # Reinicia el contador de IDs si corresponde.
    cursor.execute("""
        DELETE FROM sqlite_sequence
        WHERE name = 'usuarios'
    """)
    conexion.commit()

    mostrar_expedientes()
    limpiar_formulario()

    mostrar_estado(
        "Todos los expedientes fueron eliminados. La tabla se conserva.",
        ROJO
    )


# ==================================================
# 16. CREAR NUEVA BASE DE DATOS VACÍA
# ==================================================

def crear_nueva_base_de_datos():
    confirmar = messagebox.askyesno(
        "Reiniciar registros",
        "Se eliminarán todos los alumnos actuales.\n"
        "La estructura de la base de datos se conservará.\n\n"
        "¿Deseás continuar?"
    )

    if not confirmar:
        return

    cursor.execute("DELETE FROM usuarios")
    cursor.execute("""
        DELETE FROM sqlite_sequence
        WHERE name = 'usuarios'
    """)

    conexion.commit()

    mostrar_expedientes()
    limpiar_formulario()

    mostrar_estado("Base de datos reiniciada correctamente.", AZUL)


# ==================================================
# 17. BOTONES DE ACCIoN
# ==================================================

panel_botones = tk.Frame(principal, bg=FONDO)
panel_botones.pack(fill="x", pady=(0, 15))


def crear_boton(contenedor, texto, comando, color):
    return tk.Button(
        contenedor,
        text=texto,
        command=comando,
        bg=color,
        fg=BLANCO,
        activebackground=color,
        activeforeground=BLANCO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=10
    )


botones = [
    ("＋  Crear alumno", crear_expediente, AZUL),
    ("✎  Modificar", modificar_expediente, VERDE),
    ("⌫  Eliminar", eliminar_expediente, ROJO),
    ("↻  Actualizar", mostrar_expedientes, AZUL_OSCURO),
    ("Limpiar formulario", limpiar_formulario, GRIS),
]

for texto, comando, color in botones:
    boton = crear_boton(panel_botones, texto, comando, color)
    boton.pack(side="left", padx=(0, 7))


# ==================================================
# 18. TABLA DE EXPEDIENTES
# ==================================================

panel_tabla = tk.Frame(
    principal,
    bg=BLANCO,
    highlightbackground="#E2E8F0",
    highlightthickness=1
)
panel_tabla.pack(fill="both", expand=True)

barra_tabla = tk.Frame(panel_tabla, bg=BLANCO)
barra_tabla.pack(fill="x", padx=15, pady=12)

tk.Label(
    barra_tabla,
    text="Expedientes registrados",
    font=("Segoe UI", 13, "bold"),
    bg=BLANCO,
    fg=TEXTO
).pack(side="left")

texto_total = tk.StringVar(value="Total de estudiantes: 0")

tk.Label(
    barra_tabla,
    textvariable=texto_total,
    font=("Segoe UI", 10, "bold"),
    bg=BLANCO,
    fg=AZUL
).pack(side="right")

marco_tabla = tk.Frame(panel_tabla, bg=BLANCO)
marco_tabla.pack(fill="both", expand=True, padx=15, pady=(0, 15))

columnas = ("id", "nombre", "apellido", "edad", "dni", "turno")

tabla = ttk.Treeview(
    marco_tabla,
    columns=columnas,
    show="headings",
    selectmode="browse"
)

encabezados = {
    "id": "ID",
    "nombre": "Nombre",
    "apellido": "Apellido",
    "edad": "Edad",
    "dni": "DNI",
    "turno": "Turno"
}

anchos = {
    "id": 50,
    "nombre": 150,
    "apellido": 170,
    "edad": 70,
    "dni": 140,
    "turno": 110
}

for columna in columnas:
    tabla.heading(columna, text=encabezados[columna])
    tabla.column(
        columna,
        width=anchos[columna],
        anchor="center" if columna in ("id", "edad", "dni", "turno") else "w"
    )

barra_vertical = ttk.Scrollbar(
    marco_tabla,
    orient="vertical",
    command=tabla.yview
)

barra_horizontal = ttk.Scrollbar(
    marco_tabla,
    orient="horizontal",
    command=tabla.xview
)

tabla.configure(
    yscrollcommand=barra_vertical.set,
    xscrollcommand=barra_horizontal.set
)

tabla.grid(row=0, column=0, sticky="nsew")
barra_vertical.grid(row=0, column=1, sticky="ns")
barra_horizontal.grid(row=1, column=0, sticky="ew")

marco_tabla.rowconfigure(0, weight=1)
marco_tabla.columnconfigure(0, weight=1)

tabla.bind("<<TreeviewSelect>>", seleccionar_alumno)


# ==================================================
# 19. PIE DE PÁGINA
# ==================================================

tk.Label(
    ventana,
    text="EduGestion  •  Administracion escolar",
    font=("Segoe UI", 9),
    bg=FONDO,
    fg=GRIS
).pack(pady=(0, 10))


# ==================================================
# 20. CIERRE SEGURO
# ==================================================

def salir():
    if messagebox.askyesno(
        "Salir",
        "¿Querés cerrar el sistema?"
    ):
        conexion.close()
        ventana.destroy()


ventana.protocol("WM_DELETE_WINDOW", salir)

# Cargar alumnos al iniciar
mostrar_expedientes()

# Iniciar aplicacion
ventana.mainloop()