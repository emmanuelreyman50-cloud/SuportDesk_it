import tkinter as tk
from tkinter import messagebox
from models.usuario_model import (auto_completado,
                                  verificar_id_tecnico,
                                  tabla_usuario,
                                  agregar_usuario,
                                  buscar_usuario,
                                  actualizar_usuario,
                                  eliminar_usuario)

def auto_rellenar(event,
                  entry_id_tecnico, 
                  entry_nombre, 
                  entry_especialidad,
                  entry_correo,
                  entry_usuario,
                  entry_contraseña):
    id_buscando = entry_id_tecnico.get().strip()
    
    if not id_buscando:
        return
    
    exito, mensaje, resultado = auto_completado (id_buscando)
    
    if exito and resultado:
        for campo in [entry_id_tecnico,
                      entry_nombre,
                      entry_especialidad,
                      entry_correo]:
            campo.delete(0, tk.END)
        entry_id_tecnico.insert(0, str(resultado[0] or ""))
        entry_nombre.insert(0, str(resultado[1] or ""))
        entry_especialidad.insert(0,str(resultado[2] or ""))
        entry_correo.insert(0, str(resultado[3] or ""))
        
    if verificar_id_tecnico(id_buscando):
        
            if len(resultado) > 4:
                entry_usuario.insert(0, str(resultado[4] or ""))

            if len(resultado) > 5:
                entry_contraseña.insert(0, str(resultado[5] or ""))

            
    else:
            # dejar vacíos
            entry_usuario.delete(0, tk.END)
            entry_contraseña.delete(0, tk.END)

## GUARDAR ##
def guardar_usuario(entry_usuario, entry_contraseña, entry_id_tecnico,tree):
    usuario = entry_usuario.get().strip()
    contraseña = entry_contraseña.get().strip()
    id_tecnico = entry_id_tecnico.get().strip()
    
    if  usuario or  contraseña:
        messagebox.showwarning(
            "Aviso.",
            "Este usuario ya existe."
        )
        return
    if usuario == "" or contraseña == "":
        messagebox.showwarning(
            "Validacion.",
            "Todos los campos son obligatorios."
        )
        return
    
    ok, mensaje = agregar_usuario(usuario, contraseña, id_tecnico)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_usuario, entry_contraseña, entry_id_tecnico)
        cargar_usuarios(tree)
    else:
        messagebox.showerror("Error.", mensaje)
## BUSCAR ##
def filtrar_incidencia(entry_id,
                  entry_id_tecnico, 
                  entry_nombre, 
                  entry_correo,
                  entry_especialidad,
                  entry_usuario,
                  entry_contraseña,
                  tree):
    
    datos = buscar_usuario(
        entry_id.get().strip(),
        entry_id_tecnico.get().strip(),
        entry_nombre.get().strip(),
        entry_correo.get().strip(),
        entry_especialidad.get().strip(),
        entry_usuario.get().strip(),
        entry_contraseña.get().strip()
    )
    
    for item in tree.get_children():
        tree.delete(item)
        
    for fila in datos:
        tree.insert("", "end", values=fila)

## ACTUALIZAR ##
def usuario_actualizado(entry_id,
                        entry_usuario,
                        entry_contraseña,
                        tree
                        ):
    id_usuario = entry_id.get().strip()
    usuario = entry_usuario.get().strip()
    contraseña = entry_contraseña.get().strip()
    
    if id_usuario == "":
        messagebox.showwarning(
            "Validacion.",
            "Seleccione un producto de la tabla"
        )
        return
    
    if usuario == "" or contraseña == "":
        messagebox.showwarning(
            "Validacion.",
            "Todos los campos son obligatorios."
        )
        return
    
    ok, mensaje = actualizar_usuario(id_usuario,
                                     usuario,
                                     contraseña)
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id, entry_usuario, entry_contraseña)
        cargar_usuarios(tree)
    else:
        messagebox.showerror("Error.", mensaje)
    
## ELIMINA ##
def usuario_eliminado(entry_id, tree):
    id_usuario = entry_id.get().strip()
    
    if id_usuario == "":
        messagebox.showwarning(
            "Validacion.",
            "Selecione un usuario."
        ) 
        return
    
    confirmar = messagebox.askyesno(
        "Validacion.",
        "¿Estas seguro de eliminar esta incidencia?"
        )
        
    if not confirmar:
        return
    
    ok, mensaje = eliminar_usuario(int(id_usuario))
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id)
        cargar_usuarios(tree)
    else:
        messagebox.showerror("Error.", mensaje) 
    
def cargar_usuarios(tree):
       for item in tree.get_children():
        tree.delete(item)

       usuarios = tabla_usuario()

       for usuario in usuarios:
        tree.insert("", "end", values=usuario)
        
def selecionar_usuario(event,
                       entry_id,
                        entry_id_tecnico, 
                        entry_nombre, 
                        entry_especialidad,
                        entry_correo,
                        entry_usuario,
                        entry_contraseña, 
                          tree):
    seleccion = tree.focus()
    
    if seleccion == "":
        return
    
    valores = tree.item(seleccion,"values")
    
    if not valores:
        return
    
    entry_id.config(state="normal")
    entry_id.delete(0, tk.END)
    entry_id.insert(0, valores[0])
    entry_id.config(state="readonly")
    
    entry_id_tecnico.delete(0, tk.END)
    entry_id_tecnico.insert(0, valores[1])

    entry_nombre.delete(0, tk.END)
    entry_nombre.insert(0, valores[2])
    
    entry_especialidad.delete(0, tk.END)
    entry_especialidad.insert(0, valores[3])

    entry_correo.delete(0, tk.END)
    entry_correo.insert(0, valores[4])

    entry_usuario.delete(0, tk.END)
    entry_usuario.insert(0, valores[5])

    entry_contraseña.delete(0, tk.END)
    entry_contraseña.insert(0, valores[6])

def limpiar_campos(entry_id=None,
                   entry_id_tecnico =None, 
                  entry_nombre = None, 
                  entry_especialidad = None,
                  entry_correo = None,
                  entry_usuario =None,
                  entry_contraseña = None):
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
        
        if entry_id_tecnico:
            entry_id_tecnico.delete(0, "end")  
    
        if entry_nombre:
            entry_nombre.delete(0, "end")
        
        if entry_especialidad:    
            entry_especialidad.delete(0, "end")
            
        if entry_correo:
            entry_correo.delete(0, "end")
        
        if entry_usuario:
            entry_usuario.delete(0, "end")
            
        if entry_contraseña:
            entry_contraseña.delete(0, "end")
        

     
    