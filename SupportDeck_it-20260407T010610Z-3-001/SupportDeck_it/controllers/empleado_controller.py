from tkinter import messagebox
import tkinter as tk
from models.empleado_models import (tabla_empleado,
                                    verificar_existencia,
                                    agregar_empleado,
                                    seleccionar_empleado,
                                    actualizando_empleado,
                                    eliminar_empleado)

## TABLA DATOS Y SELECION
def cargar_empleado(tree):
       for item in tree.get_children():
        tree.delete(item)

       empleados = tabla_empleado()

       for empleado in empleados:
        tree.insert("", "end", values=empleado)
def selecionar_empleado_tabla(event,
                              tree,
                              entry_id,
                              entry_nombre,
                              entry_cargo,
                              entry_numero_telefono,
                              entry_correo):  
       seleccion = tree.focus()
       
       if seleccion =="":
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

       entry_cargo.delete(0, tk.END)
       entry_cargo.insert(0, valores[2])

       entry_numero_telefono.delete(0, tk.END)
       entry_numero_telefono.insert(0, valores[3])

       entry_correo.delete(0, tk.END)
       entry_correo.insert(0, valores[4])

##  FUNCIONES CRUD
# GUARDAR #
def guardar_nuevo_empleado(
                           entry_nombre,
                           entry_cargo,
                           entry_numero_telefono,
                           entry_correo,
                           tree):
    
    nombre = entry_nombre.get().strip()
    cargo = entry_cargo.get().strip()
    telefono = entry_numero_telefono.get().strip()
    correo = entry_correo.get().strip()
    
    if  nombre == "" or cargo == "" or telefono == "" or correo == "":
       messagebox.showwarning("Validacion.", "Todos los campos son obligatorios.") 
       return
   
    if verificar_existencia(nombre, cargo, telefono, correo):
       messagebox.showwarning(
              "Aviso.",
              "Este empleado ya exiate no se puede duplicar."
       )
       return
    
    ok, mensaje = agregar_empleado( nombre,cargo,telefono,correo) 
    
    if ok: 
           messagebox.showinfo("Exito.",mensaje)
           limpiar_campos(None,
                           entry_nombre,
                           entry_cargo,
                           entry_numero_telefono,
                           entry_correo)
           cargar_empleado(tree)
    else:
           messagebox.showerror("Error.",mensaje)
           
## BUSCAR EMPLEADO ##
def buscar_empleado(entry_nombre, 
                    entry_cargo, 
                    entry_numero_telefono,
                    entry_correo,
                    tree):
    seleccion = tree.focus()
    datos = seleccionar_empleado(
        entry_nombre.get().strip(),
        entry_cargo.get().strip(),
        entry_numero_telefono.get().strip(),
        entry_correo.get().strip()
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

        entry_cargo.delete(0, "end")
        entry_cargo.insert(0, valores[1])

        entry_numero_telefono.delete(0, "end")
        entry_numero_telefono.insert(0, valores[2])
        
        entry_correo.delete(0, "end")
        entry_correo.insert(0, valores[3])   
def filtrar_empleado(entry_nombre, entry_cargo, entry_numero_telefono,entry_correo,tree):
       
       datos = seleccionar_empleado( 
           entry_nombre.get().strip(),
           entry_cargo.get().strip(),
           entry_numero_telefono.get().strip(),
           entry_correo.get().strip()
       )
       
       for item in tree.get_children():
           tree.delete(item)
           
       for fila in datos:
            tree.insert("", "end", values=fila)
         
## ACTUALIZAR EMPLEADO ##
def actualizar_empleado(entry_id, entry_nombre, entry_cargo, entry_numero_telefono,entry_correo,tree):   
    id_empleado = entry_id.get().strip()
    nombre = entry_nombre.get().strip()
    cargo = entry_cargo.get().strip()
    telefono = entry_numero_telefono.get().strip()
    correo = entry_correo.get().strip()
    
    if id_empleado == "":
        messagebox.showwarning("Validacion.","Todos los campos son obligatorios.")
        return
    
    if nombre == "" or cargo == "" or telefono == "" or correo == "":
        messagebox.showwarning("Validacion.", "Todos los campos son oblogatorias.")
        return
    
    ok, mensaje = actualizando_empleado ( id_empleado, nombre, cargo, telefono, correo)
    
    if ok:
        messagebox.showinfo("Exito", mensaje)
    
    else:
        messagebox.showerror("Error", mensaje)
        
## ELIMINAR EMPLEADO ##
def eliminando_empleado(entry_id, tree):
    id_empleado = entry_id.get().strip()
    
    if id_empleado == "":
        messagebox.showwarning("Validacion.", "Seleccione un producto de la tabla.")
        return
    confirmar = messagebox.askyesno(
        "Confirmar Eliminacion",
        "¿Estas seguro de eliminar al empleado?"
    )
    
    if not confirmar:
        return
    
    ok, mensaje = eliminar_empleado(int(id_empleado))
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id)
        cargar_empleado(tree)
    else:
        messagebox.showerror("Error", mensaje)
        
def limpiar_campos(entry_id = None,
                   entry_nombre = None,
                   entry_cargo = None,
                   entry_numero_telefono = None,
                   entry_correo = None):
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
        if entry_nombre:
            entry_nombre.delete(0, "end")
        if entry_cargo:
            entry_cargo.delete(0, "end")
        if entry_numero_telefono:    
            entry_numero_telefono.delete(0, "end")
        if entry_correo:
            entry_correo.delete(0, "end")
        