import tkinter as tk
from tkinter import messagebox

# Función para agregar tarea
def agregar_tarea():
    tarea = entrada.get()

    if tarea != "":
        lista_tareas.insert(tk.END, tarea)
        entrada.delete(0, tk.END)
    else:
        messagebox.showwarning("Advertencia", "Escribe una tarea")

# Función para eliminar tarea
def eliminar_tarea():
    try:
        indice = lista_tareas.curselection()[0]
        lista_tareas.delete(indice)
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

# Ventana principal
ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x500")
ventana.config(bg="#f0f0f0")

# Título
titulo = tk.Label(
    ventana,
    text="Mis Tareas",
    font=("Arial", 20, "bold"),
    bg="#f0f0f0"
)
titulo.pack(pady=10)

# Entrada
entrada = tk.Entry(
    ventana,
    font=("Arial", 14),
    width=25
)
entrada.pack(pady=10)

# Botón agregar
boton_agregar = tk.Button(
    ventana,
    text="Agregar",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    command=agregar_tarea
)
boton_agregar.pack(pady=5)

# Lista de tareas
lista_tareas = tk.Listbox(
    ventana,
    font=("Arial", 14),
    width=30,
    height=15
)
lista_tareas.pack(pady=10)

# Botón eliminar
boton_eliminar = tk.Button(
    ventana,
    text="Eliminar",
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
    command=eliminar_tarea
)
boton_eliminar.pack(pady=5)

# Ejecutar app
ventana.mainloop()