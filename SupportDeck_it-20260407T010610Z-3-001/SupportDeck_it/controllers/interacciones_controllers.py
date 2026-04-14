import tkinter as tk
from tkinter import messagebox
from models.interaccion_models import (auto_completar_interacciones, 
                                       verificar_interacciones,
                                       agregar_interacciones,
                                       tabla_interaciones,
                                       buscar_interaccion)

### AUTO-COMPLETAR ###
def completado_auto(event,
                    entry_id_tiket,
                    entry_tecnico,
                    entry_id_tecnico):
    id_buscado = entry_id_tiket.get().strip()
    
    if not id_buscado:
        return
    
    exito, mensaje, resultado = auto_completar_interacciones(id_buscado)
    
    if exito and resultado:
        
        for campo in [entry_id_tiket,entry_tecnico, entry_id_tecnico]:
            campo.delete(0, tk.END)
            
        entry_id_tiket.insert(0, str(resultado[0] or ""))
        
        if verificar_interacciones(id_buscado):
            if len(resultado) > 1:
                entry_tecnico.insert (0, str(resultado[1] or ""))
                entry_id_tecnico.insert (0, str(resultado[2] or ""))
        
        else:
            entry_tecnico.delete(0, tk.END)
            entry_id_tecnico.delete(0, tk.END)
            
    else:
        print(f"Aviso: {mensaje}")
        
## GUARDAR ##
def guardar_interacciones(entry_id_tiket,
                          entry_id_tecnico,                
                          entry_descripcion,
                          entry_fecha,
                          tree):
    id_tiket = entry_id_tiket.get().strip()
    id_tecnico = entry_id_tecnico.get().strip()
    descripcion = entry_descripcion.get().strip()
    fecha = entry_fecha.get().strip() 
    
    if id_tiket == "" or descripcion == "" or fecha == "":
        messagebox.showwarning(
            "Validacion.",
            "Todos los campos son obligatorias,"
        )
        return
    try:
        id_tiket = int(id_tiket)

    except ValueError:
        messagebox.showwarning(
            "Validacion.",
            "El ID del tecnico debe de ser positivo"
        )
        return
    
    if not verificar_interacciones(id_tiket):
        messagebox.showwarning(
            "Aviso.",
            "Este tiket no existe."
        )
        return
    ok, mensaje = agregar_interacciones (id_tiket,descripcion,fecha,id_tecnico)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_compos(None,
                       entry_id_tiket,
                       entry_id_tecnico,
                       entry_descripcion,
                       entry_fecha)
        cargar_interacciones(tree)
    else:
        messagebox.showerror("Error", mensaje)
        
## FILTRAR ##
def filtrar_interacciones(entry_id,
                          entry_id_tiket,
                          entry_id_tecnico,
                          entry_tecnico,                
                          entry_descripcion,
                          entry_fecha,
                          tree ):
    datos =buscar_interaccion(
        entry_id.get().strip(),
        entry_id_tiket.get().strip(),
        entry_id_tecnico.get().strip(),
        entry_tecnico.get().strip(),
        entry_descripcion.get().strip(),
        entry_fecha.get().strip()
    )
    for item in tree.get_children():
        tree.delete(item)
        
    for fila in datos:
        tree.insert("", "end", values=fila)
    

def cargar_interacciones(tree):
       for item in tree.get_children():
        tree.delete(item)

       interacciones = tabla_interaciones()

       for interaccion in interacciones:
        tree.insert("", "end", values=interaccion)
                
def limpiar_compos(entry_id = None,
                   entry_id_tiket =None,
                   entry_id_tecico = None,
                   entry_tecnico = None,
                   entry_descripcion = None,
                   entry_fecha = None):
    
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
            
        if entry_id_tiket:
            entry_id_tiket.delete(0, "end")
        
        if entry_id_tecico:
            entry_id_tecico.delete(0, "end")
        
        if entry_tecnico:    
            entry_tecnico.delete(0, "end")

        
        if entry_descripcion:
            entry_descripcion.delete(0, "end")
    
        if entry_fecha:
            entry_fecha.delete(0, "end")
               

     