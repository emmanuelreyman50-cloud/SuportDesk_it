from tkinter import messagebox
import tkinter as tk
from models.tecnico_model import (tabla_tecnico,
                                  agregar_tecnico,
                                  verificar_existencia,
                                  seleccionar_tecnico,
                                  actualizar_Tecnico,
                                  elimiar_tecnico
                                   )
## TABLA DATOS Y SELECION ##
def cargar_tecnico(tree):
    for item in tree.get_children():
        tree.delete(item)
        
    tecnicos = tabla_tecnico()
        
    for tecnico in tecnicos:
        tree.insert("", "end", values=tecnico)
def seleccionar_tecnico_tabla(event,
                              tree,
                              entry_id,
                              entry_nombre,
                              entry_especialidad,
                              entry_numero_telefono,
                              entry_correo,
                              entry_estado):
        seleccion = tree.focus()
        
        if seleccion == "":
            return
        valores = tree.item(seleccion, "values")
        
        if not valores:
            return
        
        entry_id.config(state="normal")
        entry_id.delete(0, tk.END)
        entry_id.insert(0, valores[0])
        entry_id.config(state="readonly")
        
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, valores[1])

        entry_especialidad.delete(0, tk.END)
        entry_especialidad.insert(0, valores[2])

        entry_numero_telefono.delete(0, tk.END)
        entry_numero_telefono.insert(0, valores[3])

        entry_correo.delete(0, tk.END)
        entry_correo.insert(0, valores[4])
        
        entry_estado.delete(0, tk.END)
        entry_estado.insert(0, valores[5])

## FUNCIONES CRUD ##
# GUARDAR #
def guardar_tecnico(entry_nombre,
                    entry_especialidad,
                    entry_numero_telefono,
                    entry_correo,
                    entry_estado,
                    tree):
    
    nombre = entry_nombre.get().strip()
    especialidad = entry_especialidad.get().strip()
    telefono = entry_numero_telefono.get().strip()
    correo = entry_correo.get().strip()
    estado = entry_estado.get().strip()
    
    if nombre == "" or especialidad == "" or telefono == "" or correo == "" or estado == "":
        messagebox.showwarning("Validacion.", "Todos los campos son oblogatorios.")
        return
    
    if verificar_existencia(nombre, especialidad, telefono, correo, estado):
        messagebox.showwarning(
            "Aviso.",
            "Este empleado ya exite no se puede duplicar,"
        )
        return
    
    ok, mensaje = agregar_tecnico ( nombre, especialidad, telefono, correo, estado)
    
    if ok:
          messagebox.showinfo("Exito.", mensaje)
          limpiar_campos(None,
                        entry_nombre,
                        entry_especialidad,
                        entry_numero_telefono,
                        entry_correo,
                        entry_estado)
          cargar_tecnico(tree)
    else :
           messagebox.showerror("Error.",mensaje)

## BUSCAR ##
def buscar_tecnico(
                    entry_nombre,
                    entry_especialidad,
                    entry_numero_telefono,
                    entry_correo,
                    entry_estado,
                    tree):
    
    seleccion = tree.focus()
    datos = seleccionar_tecnico(
        entry_nombre.get().strip(),
        entry_especialidad.get().strip(),
        entry_numero_telefono.get().strip(),
        entry_correo.get().strip(),
        entry_estado.get().strip()  
    )
     
    for item in tree.get_children():
        tree.delete(item)
    
    for fila in datos:
        tree.insert("", "and", values=fila)
    
    if seleccion == "":
        return
    
    valores = tree.item(seleccion, "values")
    
    if not valores:
        return
    
    if valores is not None:
        
        entry_nombre.delete(0, "end")
        entry_nombre.insert(0, valores[0])

        entry_especialidad.delete(0, "end")
        entry_especialidad.insert(0, valores[1])

        entry_numero_telefono.delete(0, "end")
        entry_numero_telefono.insert(0, valores[2])
        
        entry_correo.delete(0, "end")
        entry_correo.insert(0, valores[3])
        
        entry_estado.delete(0, "end")
        entry_estado.insert(0, valores[3])
def filtrar_empleado(entry_nombre,
                    entry_especialidad,
                    entry_numero_telefono,
                    entry_correo,
                    entry_estado,
                    tree):
    datos = seleccionar_tecnico(
        entry_nombre.get().strip(),
        entry_especialidad.get().strip(),
        entry_numero_telefono.get().strip(),
        entry_correo.get().strip(),
        entry_estado.get().strip() 
    )
    
    for item in tree.get_children():
        tree.delete(item)
    
    for fila in datos:
        tree.insert("", "end", values=fila)
  
## ACTUALIZAR TECNICO ## 
def actualizar_tecnico(entry_id,
                    entry_nombre,
                    entry_especialidad,
                    entry_numero_telefono,
                    entry_correo,
                    entry_estado,
                    tree):
    id_tecnico = entry_id.get().strip()
    nombre = entry_nombre.get().strip()
    especialidad = entry_especialidad.get().strip()
    telefono = entry_numero_telefono.get().strip()
    correo = entry_correo.get().strip()
    estado = entry_estado.get().strip()
    
    if id_tecnico == "":
        messagebox.showwarning(
            "Validacion.",
            "Todos los campos son obligatorios."
        )
        return
    
    if nombre == "" or especialidad == "" or telefono == "" or correo == "" or estado == "":
        messagebox.showwarning(
            "Validacion.",
            "Todos los campos son obligatorias."
        )
        return
    
    ok, mensaje = actualizar_Tecnico(id_tecnico, nombre, especialidad, telefono, correo,estado)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
    else:
        messagebox.showerror("Error.", mensaje)
    
## ELIMINAR TECNICO
def eliminando_tecnico(entry_id, tree):
    id_tecnico = entry_id.get().strip()
    
    if id_tecnico == "" :
        messagebox.showwarning(
            "Validacion.",
            "Selecione un tecnico de la tabla."
        )
        return
    confirmar = messagebox.askyesno(
        "Conformar Eliminacion",
        "¿Estas seguro de eliminar al tecnico"
    )
    
    if not confirmar:
        return
    
    ok, mensaje = elimiar_tecnico(id_tecnico)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id)
        cargar_tecnico(tree)
    else:
        messagebox.showerror("Error", mensaje)
    
    

def limpiar_campos(entry_id = None,
                   entry_nombre = None,
                   entry_especialidad = None,
                   entry_numero_telefono = None,
                   entry_correo = None,
                   entry_estado = None):
    
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
            
        if entry_nombre:
            entry_nombre.delete(0, "end")
            
        if entry_especialidad:
            entry_especialidad.delete(0, "end")
            
        if entry_numero_telefono:    
            entry_numero_telefono.delete(0, "end")
            
        if entry_correo:
            entry_correo.delete(0, "end")
            
        if entry_estado:
            entry_estado.delete(0, "end")