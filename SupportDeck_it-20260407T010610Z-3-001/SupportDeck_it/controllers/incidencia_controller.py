import tkinter as tk
from tkinter import messagebox
from models.categoria_model import (buscar_empleado,
                                    agregar_incidencia,
                                    verificar_id_empleado,
                                    tabla_incidencia,
                                    buscar_incidencia,
                                    actualizar_incidencia,
                                    eliminar_incidencia,
                                    incidencia_todos,
                                    incidencia_hardware,
                                    incidencia_software,
                                    incidencia_accesos,
                                    incidencia_red,
                                    incidencias_otros)

## AUTO-COMPLETADO DEL FORMULARIO ##
def auto_buscar_empleado(event,
                         entry_id_solicitante,
                         entry_solicitante):
    
    id_buscando = entry_id_solicitante.get().strip()
    
    if not id_buscando:
        return
    
    exito, mensaje, resultado = buscar_empleado(id_buscando)
    
    if exito and resultado:
        for campo in [entry_id_solicitante, entry_solicitante]:
            campo.delete(0, tk.END)
        
        entry_id_solicitante.insert(0, str(resultado[0] or "")) 
        entry_solicitante.insert(0, str(resultado[1] or ""))
    
    
        
#### OPERACON CRUD ####
## GUARDAR INCIDENCIA ##
def guadar_incidencia(entry_id_solicitante, 
                      entry_equipo,
                      entry_descripcion, 
                      entry_categoria_incidencia,
                      entry_estado,
                      tree):
    id_solicitante = entry_id_solicitante.get().strip()
    equipo = entry_equipo.get().strip()
    descripcion = entry_descripcion.get().strip()
    tipo_incidencia = entry_categoria_incidencia.get().strip()
    estado = entry_estado.get().strip()
    
    if not verificar_id_empleado(id_solicitante):
        messagebox.showwarning(
            "Aviso.",
            "Este empleado no existe. ") 
        return
    if id_solicitante == "" or  equipo == "" or descripcion == "" or tipo_incidencia == "" or estado == "":
        messagebox.showwarning("Validacion.","Todos los campos son obligatorios")
        return
    
    try:
        id_solicitante = int(id_solicitante)
    except ValueError:
        messagebox.showwarning("Validacion.", "ID solicitande debe de ser entero."
                               )
        return
    
    if id_solicitante < 0:
        messagebox.showwarning(
            "Validacion.",
            "ID solicitante no puede ser negativo."
        )
        return
    ok, mensaje = agregar_incidencia(id_solicitante, equipo, descripcion, tipo_incidencia, estado)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(None,
                   entry_id_solicitante, 
                   entry_equipo, 
                   entry_descripcion,
                   entry_categoria_incidencia, 
                   entry_estado)
        cargar_incidencias(tree)
    else:
        messagebox.showerror("Error", mensaje)

## BUSCAR Y FILTAR ##
def filtrar_incidencia(entry_id_solicitante, 
                       entry_solicitante,
                       entry_equipo, 
                       entry_descripcion,
                       entry_categoria_incidencia, 
                       entry_estado,
                       tree):
    datos = buscar_incidencia(
        entry_id_solicitante.get().strip(),
        entry_solicitante.get().strip(),
        entry_equipo.get().strip(),
        entry_descripcion.get().strip(),
        entry_categoria_incidencia.get().strip(),
        entry_estado.get().strip()
    )
    
    for item in tree.get_children():
        tree.delete(item)
        
    for fila in datos:
        tree.insert("", "end", values=fila)
    
## ACTUALIZAR INCIDENCIA ##
def actualizando_incidenica(entry_id,
                        entry_equipo, 
                        entry_descripcion,
                        entry_categoria_incidencia, 
                        entry_estado,
                        tree):
    id_incidencia = entry_id.get().strip()
    equipo = entry_equipo.get().strip()
    descripcion = entry_descripcion.get().strip()
    tipo_incidencia = entry_categoria_incidencia.get().strip()
    estado = entry_estado.get().strip()
    
    if id_incidencia == "":
        messagebox.showwarning(
            "Validacon.",
            "Seleccione un producto de la tabla."
        )
        return
    
    if equipo == "" or descripcion == "" or tipo_incidencia == "" or estado == "":
        messagebox.showwarning("Validacion.",
                               "Todos los campos son obligatorios.")
        return
    
    ok, mensaje = actualizar_incidencia(id_incidencia,
                                        equipo,
                                        descripcion,
                                        tipo_incidencia,
                                        estado)
    
    if ok:
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id,
                        entry_equipo, 
                        entry_descripcion,
                        entry_categoria_incidencia, 
                        entry_estado,)
        cargar_incidencias(tree)
    else:
        messagebox.showerror("Error", mensaje)

## ELIMINAR INCIDENCIA ##
def eliminando_incidencia(entry_id, tree):
    id_incidencia = entry_id.get().strip()
    
    if id_incidencia == "":
        messagebox.showwarning("Validacion.",
                               "Seleccione una incidencia de a tabla.")
        return
    
    confirmar = messagebox.askyesno(
        "Confirmar eliminacion",
        "¿Estas seguro de eliminar esta incidencia?"
    )
    
    if not confirmar:
        return
    
    ok, mensaje = eliminar_incidencia(int(id_incidencia))
    
    if ok :
        messagebox.showinfo("Exito.", mensaje)
        limpiar_campos(entry_id)
        cargar_incidencias(tree)
    else:
        messagebox.showerror("Error.", mensaje)
        
#### TIPO DE INCIDENCIA ####
##INCIDENCIA TODOS ##
def todos_incidencias(tree):
    ok, mensaje, datos = incidencia_todos()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)
        
## HARDWARE ##
def hardware_incidencia(tree):
    ok, mensaje, datos = incidencia_hardware()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)

## SOFTWARE ##
def software_incidencia(tree):
    ok, mensaje, datos = incidencia_software()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)

## ACCESOS ##
def accesos_incidencia(tree):
    ok, mensaje, datos = incidencia_accesos()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)

## RED ##
def red_incidencia(tree):
    ok, mensaje, datos = incidencia_red()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)

## OTROS ##

def otros_incidencia(tree):
    ok, mensaje, datos = incidencias_otros()
    
    if not ok:
        messagebox.showerror("Error", mensaje)
        return
    
    for fila in tree.get_children():
        tree.delete(fila)
    
    for registro in datos:
        tree.insert("", "end", values=registro)


## CARGAR INCIDENICA TABLA ##
def cargar_incidencias(tree):
       for item in tree.get_children():
        tree.delete(item)

       incidencias = tabla_incidencia()

       for incidencia in incidencias:
        tree.insert("", "end", values=incidencia)        

##SELECCIONAR ##
def selecionar_incidencia(event,
                          entry_id,
                          entry_id_solicitante, 
                          entry_solicitante, 
                          entry_equipo, 
                          entry_descripcion,
                          entry_categoria_incidencia, 
                          entry_estado, 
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

    entry_id_solicitante.delete(0, tk.END)
    entry_id_solicitante.insert(0, valores[1])
    
    entry_solicitante.delete(0, tk.END)
    entry_solicitante.insert(0, valores[2])

    entry_equipo.delete(0, tk.END)
    entry_equipo.insert(0, valores[3])

    entry_descripcion.delete(0, tk.END)
    entry_descripcion.insert(0, valores[4])

    entry_categoria_incidencia.delete(0, tk.END)
    entry_categoria_incidencia.insert(0, valores[5])

    entry_estado.delete(0, tk.END)
    entry_estado.insert(0, valores[6])
    
        
def limpiar_campos(entry_id = None,
                   entry_id_solicitante = None, 
                   entry_solicitante = None, 
                   entry_equipo = None, 
                   entry_descripcion = None,
                   entry_categoria_incidencia = None, 
                   entry_estado = None):
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
    
        if entry_id_solicitante:
            entry_id_solicitante.delete(0, "end")
        
        if entry_solicitante:    
            entry_solicitante.delete(0, "end")
            
        if entry_equipo:
            entry_equipo.delete(0, "end")
        
        if entry_descripcion:
            entry_descripcion.delete(0, "end")
            
        if entry_categoria_incidencia:
            entry_categoria_incidencia.delete(0, "end")
        
        if entry_estado:
            entry_estado.delete(0, "end")
               

     
    