import tkinter as tk
from tkinter import messagebox
from models.ticket_model import (
                                agregar_ticket,
                                buscar_tiket,
                                actualiza_tiket,
                                eliminar_tiket,
                                tabla_tikets,
                                verificar_id_incidencia
                                ) 
from models.ticket_model import buscar_incidencia_con_empleado


## AUTO-COMPLETADO DEL FORMULARIO##
def auto_buscar_incidencia(event, 
                           entry_id_incidencia,
                           entry_id_empleado, 
                           entry_solicitante,
                           entry_descripcion, 
                           entry_categoria,
                           entry_prioridad,
                           entry_asignado,
                           entry_estado):
    
    id_buscado = entry_id_incidencia.get().strip()
    
    if not id_buscado:
        return 

    exito,mensaje, resultado = buscar_incidencia_con_empleado(id_buscado)
    
    if exito and resultado:
       
        for campo in [entry_id_incidencia,entry_id_empleado, entry_solicitante, entry_descripcion, entry_categoria,entry_prioridad, entry_asignado, entry_estado]:
            campo.delete(0, tk.END)
        
        entry_id_incidencia.insert(0, str(resultado[0] or ""))
        entry_id_empleado.insert(0, str(resultado[1] or ""))
        entry_solicitante.insert(0, str(resultado[2] or ""))
        entry_descripcion.insert(0, str(resultado[3] or ""))
        entry_categoria.insert(0, str(resultado[4] or ""))

        # verificar si ya existe ticket
        if verificar_id_incidencia(id_buscado):
            if len(resultado) > 5:
                entry_prioridad.insert(0, str(resultado[5] or ""))

            if len(resultado) > 6:
                entry_asignado.insert(0, str(resultado[6] or ""))

            if len(resultado) > 7:
                entry_estado.insert(0, str(resultado[7] or ""))

        else:
            # dejar vacíos
            entry_prioridad.delete(0, tk.END)
            entry_asignado.delete(0, tk.END)
            entry_estado.delete(0, tk.END)

    
    else:
        
        print(f"Aviso: {mensaje}")
        
mapa_categorias={}

## GUARDAR TICKET ##
def guardar_tiket( entry_id_incidencia,entry_id_empleado,entry_solicitante,entry_descripcion,entry_categoria, entry_prioridad,entry_asignado, entry_estado, tree):
    
    id_incidencia = entry_id_incidencia.get().strip()
    id_empleado = entry_id_empleado.get().strip()
    nombre = entry_solicitante.get().strip()
    descripcion = entry_descripcion.get().strip()
    categoria = entry_categoria.get().strip()
    prioridad = entry_prioridad.get().strip()
    asignado = entry_asignado.get().strip()
    estado = entry_estado.get().strip()
    
    if verificar_id_incidencia(id_incidencia):
        messagebox.showwarning(
        "Aviso",
        "Esta incidencia ya está registrada y no se puede duplicar."
    )
        return
    
    if   id_incidencia == "" or  id_empleado == "" or nombre =="" or descripcion == "" or categoria == "" or prioridad == "" or asignado == "" or estado == "" :
        messagebox.showwarning("Validacion", "Todos los campos son obligatorios.")
        return
    try:
        id_incidencia = int(id_incidencia)
        id_empleado = int (id_empleado)
    except ValueError:
        messagebox.showwarning("Validacion", "id_incidencia e id_empleado deben de ser entero." )
        return
    
    if id_incidencia < 0 or id_empleado < 0:
        messagebox.showwarning("Validacion", "ID incidencia y ID empleado no pueden ser negativos.")
        return 

    
    ok, mensaje =   agregar_ticket(id_incidencia, id_empleado, descripcion, prioridad, asignado)
    
    if ok:
        messagebox.showinfo("Exito", mensaje)
        limpiar_campos(None,entry_id_incidencia,entry_id_empleado,entry_solicitante,entry_descripcion,entry_categoria, entry_prioridad,entry_asignado, entry_estado)
        cargar_tikets(tree)
        
    else:
        messagebox.showerror("Error", mensaje)
        
 ###BUSCAR TICKET O SELECIONAR       
        
## BUSCAR TIKET Y FILTAR BUSQUEDA  ##
def busco_tiket( entry_id_incidencia,entry_id_empleado,entry_solicitante,entry_descripcion,entry_categoria,entry_prioridad,entry_asignado,entry_estado, tree):
    seleccion = tree.focus()
    
    datos = buscar_tiket(
        entry_id_incidencia.get().strip(),
        entry_id_empleado.get().strip(),
        entry_solicitante.get().strip(),
        entry_descripcion.get().strip(),
        entry_categoria.get().strip(),
        entry_prioridad.get().strip(),
        entry_asignado.get().strip(),
        entry_estado.get().strip()
    )
    
    for item in tree.get_children():
        tree.delete(item)

    
    for fila in datos:
        tree.insert("", "end", values=fila)
        
    if seleccion == "":
        return
    
    valores = tree.item(seleccion, "values")
    
    if not valores:
        return 
    
    if valores is not None:
        
        
        entry_id_incidencia.delete(0, "end")
        entry_id_incidencia.insert(0, valores[0])

        entry_id_empleado.delete(0, "end")
        entry_id_empleado.insert(0, valores[1])

        entry_solicitante.delete(0, "end")
        entry_solicitante.insert(0, valores[2])
        
        entry_descripcion.delete(0, "end")
        entry_descripcion.insert(0, valores[3])

        entry_categoria.delete(0, "end")
        entry_categoria.insert(0, valores[4])

        entry_prioridad.delete(0, "end")
        entry_prioridad.insert(0, valores[5])
        
        entry_asignado.delete(0, "end")
        entry_asignado.insert(0, valores[6])

        entry_estado.delete(0, "end")
        entry_estado.insert(0, valores[7])
        
def filtrar_tiket(entry_id_incidencia, entry_id_empleado,
                  entry_solicitante, entry_descripcion,
                  entry_categoria, entry_prioridad,
                  entry_asignado, entry_estado, tree):

    datos = buscar_tiket(
        entry_id_incidencia.get().strip(),
        entry_id_empleado.get().strip(),
        entry_solicitante.get().strip(),
        entry_descripcion.get().strip(),
        entry_categoria.get().strip(),
        entry_prioridad.get().strip(),
        entry_asignado.get().strip(),
        entry_estado.get().strip()
    )

    for item in tree.get_children():
        tree.delete(item)

    for fila in datos:
        tree.insert("", "end", values=fila)   

## ACTUALIZAR INFORMACION DEL TICKET##
def actualizar_tiket(entry_id,entry_descripcion,entry_prioridad,entry_asignado,entry_estado, tree):    
    id_tiket = entry_id.get().strip()
    descripcion = entry_descripcion.get().strip()
    prioridad = entry_prioridad.get().strip()
    asignado = entry_asignado.get().strip()
    estado = entry_estado.get().strip()
    
    
    if id_tiket == "":
        messagebox.showwarning("validacion", "seleccione un producto de la tabla.")
        return
    
    if   descripcion == ""  or prioridad == "" or asignado == "" or estado == "" :
        messagebox.showwarning("Validacion", "Todos los campos son obligatorios.")
        return
    

    
    ok, mensaje = actualiza_tiket( id_tiket,  descripcion, prioridad, asignado, estado)
    
    if ok:
        messagebox.showinfo("Exito", mensaje)
        limpiar_campos(entry_id, entry_descripcion, entry_prioridad, entry_asignado, entry_estado)
        cargar_tikets(tree)
    else: messagebox.showerror("Error", mensaje)
    
    
## ELIMINAR TIKET
def elimina_tiket(entry_id, tree ):
    id_tiket = entry_id.get().strip()
    
    if id_tiket == "":
        messagebox.showwarning("validacion","Seleccione un producto de la tabla")
        return
    
    confirmar = messagebox.askyesno(
        "Confirmar eliminacion",
        "¿Estas seguro de eliminar el tiket selecionado?"
    )
    
    if not confirmar:
        return
    
    ok, mensaje = eliminar_tiket(int(id_tiket))
    
    if ok:
        messagebox.showinfo("Exito", mensaje)
        limpiar_campos(entry_id)
        cargar_tikets(tree)
    
    else:
        messagebox.showerror("Error", mensaje)
        
## CARGAR TIKET Y SELECIONAR TIKET DE LA TABLA              
def cargar_tikets(tree):
       for item in tree.get_children():
        tree.delete(item)

       tickets = tabla_tikets()

       for tiket in tickets:
        tree.insert("", "end", values=tiket)
def seleccionar_tiket(event,
                      entry_id,
                      entry_id_incidencia,
                      entry_id_empleado,
                      entry_solicitante,
                      entry_descripcion,
                      entry_categoria,
                      entry_prioridad,
                      entry_asignado,
                      entry_estado,
                      tree):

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

    entry_id_incidencia.delete(0, tk.END)
    entry_id_incidencia.insert(0, valores[1])

    entry_id_empleado.delete(0, tk.END)
    entry_id_empleado.insert(0, valores[2])

    entry_solicitante.delete(0, tk.END)
    entry_solicitante.insert(0, valores[3])

    entry_descripcion.delete(0, tk.END)
    entry_descripcion.insert(0, valores[4])

    entry_categoria.delete(0, tk.END)
    entry_categoria.insert(0, valores[5])

    entry_prioridad.delete(0, tk.END)
    entry_prioridad.insert(0, valores[6])

    entry_asignado.delete(0, tk.END)
    entry_asignado.insert(0, valores[7])

    entry_estado.delete(0, tk.END)
    entry_estado.insert(0, valores[8])

## LIMPIAR CAMPOS ##    
def limpiar_campos(entry_id = None,
                   entry_id_incidencia = None,
                   entry_id_empleado = None,
                   entry_solicitante = None,
                   entry_descripcion = None,
                   entry_categoria = None,
                   entry_prioridad = None,
                   entry_asignado =None,
                   entry_estado = None):
        if entry_id :
            entry_id.config(state="normal")
            entry_id.delete(0, "end")
            entry_id.config(state="readonly")
        if entry_id_incidencia:
            entry_id_incidencia.delete(0, "end")
        if entry_id_empleado:
            entry_id_empleado.delete(0, "end")
        if entry_solicitante:    
            entry_solicitante.delete(0, "end")
        if entry_descripcion:
            entry_descripcion.delete(0, "end")
        if entry_categoria:
            entry_categoria.delete(0, "end")
        if entry_prioridad:
            entry_prioridad.delete(0, "end")
        if entry_asignado:
            entry_asignado.delete(0, "end")
        if entry_estado:
            entry_estado.delete(0, "end")
               

     
    
               
