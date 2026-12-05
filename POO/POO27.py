# Agenda de contactos
# entry para el nombre
# entry para el numero
# un boton para agendar contactos
# un boton para eliminar contactos
# un boton para mostrar todos los contactos
# un boton para buscar contactos
# manejar en un area donde se muestran los resultados (labels, text o listbox)
# funciones: buscar contacto, eliminar contacto, mostrar estado
# global se usa para objetos

import tkinter as tk

# creo la ventana
ventana = tk.Tk()
ventana.title('Agenda de contactos')
ventana.geometry('600x400')

# creo la etiqueta donde muestro los mensajes
etiqueta = tk.Label(ventana, text="")
etiqueta.grid(row=0, column=0, columnspan=2)

# aca esta la entrada 1 para el nombre
entrada1 = tk.Entry(ventana)
entrada1.grid(row=1, column=0)

# aca esta la entrada 2 para el numero
entrada2 = tk.Entry(ventana)
entrada2.grid(row=1, column=1)

# creo el diccionario vacio donde voy a guardar los contactos
diccionario_contacto = {}


def agendar_contactos():
    # leo el telefono de la entrada2
    texto2 = entrada2.get()
    if texto2 == "":
        etiqueta.config(text='Escriba un telefono valido')
        return
    try:
        telefono = int(texto2)
    except ValueError:
        etiqueta.config(text='Escriba un numero valido')
        return
    # leo el nombre de la entrada1
    nombre = entrada1.get()
    if nombre == "":
        etiqueta.config(text='Escriba un nombre valido')
        return
    # guardo el contacto en el diccionario
    diccionario_contacto[nombre] = {"Telefono": telefono}
    etiqueta.config(text='Contacto agregado correctamente!')
    # limpio las entradas
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)


def eliminar_contacto():
    # para eliminar solo necesito el nombre, no el telefono
    nombre = entrada1.get()
    if nombre == "":
        etiqueta.config(text='Escriba el nombre del contacto a eliminar')
        return
    # verifico si existe antes de eliminar
    if nombre in diccionario_contacto:
        del diccionario_contacto[nombre]
        etiqueta.config(text='Contacto eliminado correctamente!')
    else:
        etiqueta.config(text='No se encuentra el contacto que busca!')
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)


def mostrar_contactos():
    # si esta vacio, aviso
    if len(diccionario_contacto) == 0:
        etiqueta.config(text='No hay contactos en la agenda')
        return
    # armo un texto con todos los contactos
    texto = "Lista de contactos:\n"
    for nombre in diccionario_contacto:
        telefono = diccionario_contacto[nombre]["Telefono"]
        texto += f"{nombre} - {telefono}\n"
    etiqueta.config(text=texto)


def buscar_contactos():
    nombre = entrada1.get()
    if nombre == "":
        etiqueta.config(text='Escriba el nombre a buscar')
        return
    if nombre in diccionario_contacto:
        telefono = diccionario_contacto[nombre]["Telefono"]
        etiqueta.config(text=f"{nombre} - {telefono}")
    else:
        etiqueta.config(text='No se encuentra el contacto que busca!')
    entrada1.delete(0, tk.END)


# Botones
boton_agregar_contactos = tk.Button(ventana, text='Agendar', command=agendar_contactos)
boton_agregar_contactos.grid(row=2, column=0)

boton_eliminar_contacto = tk.Button(ventana, text='Eliminar', command=eliminar_contacto)
boton_eliminar_contacto.grid(row=2, column=1)

boton_mostrar_contacto = tk.Button(ventana, text='Mostrar', command=mostrar_contactos)
boton_mostrar_contacto.grid(row=3, column=0)

boton_buscar_contactos = tk.Button(ventana, text='Buscar', command=buscar_contactos)
boton_buscar_contactos.grid(row=3, column=1)

# Ventana mainloop
ventana.mainloop()
# Segunda version con Text y messagebox
from tkinter import messagebox
import tkinter as tk

# diccionario de contactos
contactos = {}


def agregar_contacto():
    # leo el nombre y el telefono de sus entradas correspondientes
    nombre = entry_nombre.get().strip()
    telefono = entry_telefono.get().strip()   # CORREGIDO: antes leias entry_nombre
    if nombre == "" or telefono == "":
        messagebox.showwarning('Error', 'No metiste nada de capo!')
        return
    if nombre in contactos:
        messagebox.showwarning('Error', 'Contacto duplicado!')
        return
    # guardo el contacto
    contactos[nombre] = telefono
    # limpio el area de texto y muestro mensaje
    resultado.delete(1.0, tk.END)
    resultado.insert(tk.END, f"Contacto: {nombre} se agrego\n")
    # limpio las entradas
    entry_nombre.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)


def buscar_contacto():
    nombre = entry_nombre.get().strip()
    resultado.delete(1.0, tk.END)
    if nombre in contactos:
        resultado.insert(tk.END, f"El contacto {nombre} se encuentra. Telefono: {contactos[nombre]}")
    else:
        resultado.insert(tk.END, f"El contacto NO se encuentra en la agenda")


def eliminar_contacto():
    nombre = entry_nombre.get().strip()
    resultado.delete(1.0, tk.END)
    if nombre in contactos:
        del contactos[nombre]
        resultado.insert(tk.END, f"El contacto {nombre} fue ELIMINADO de la agenda")
    else:
        resultado.insert(tk.END, f"El contacto NO se encuentra en la agenda")
    entry_nombre.delete(0, tk.END)


def mostrar_contactos():
    resultado.delete(1.0, tk.END)
    if len(contactos) == 0:
        messagebox.showwarning('Aviso', 'NO tenes contactos y amigos :(')
        return
    # recorro el diccionario ordenado por nombre
    for nombre in sorted(contactos):
        # CORREGIDO: antes decias contactos(nombre) con parentesis, debe ser corchetes
        resultado.insert(tk.END, f"{nombre} - {contactos[nombre]}")


# creo la ventana
ventana = tk.Tk()
ventana.title('Agenda de contactos')
ventana.geometry('500x500')

# etiquetas
tk.Label(ventana, text='Nombre').pack(pady=5)
entry_nombre = tk.Entry(ventana, width=30)
entry_nombre.pack()

tk.Label(ventana, text='Telefono').pack(pady=5)
entry_telefono = tk.Entry(ventana, width=30)
entry_telefono.pack()

# Botones (CORREGIDO: antes todos decian 'Eliminar' y llamaban a funciones equivocadas)
tk.Button(ventana, text='Agregar', command=agregar_contacto).pack(pady=5)
tk.Button(ventana, text='Eliminar', command=eliminar_contacto).pack(pady=5)
tk.Button(ventana, text='Buscar', command=buscar_contacto).pack(pady=5)
tk.Button(ventana, text='Mostrar', command=mostrar_contactos).pack(pady=5)

# area de texto para mostrar resultados
resultado = tk.Text(ventana, width=40, height=15)
resultado.pack(pady=10)

ventana.mainloop()