import tkinter as tk
from tkinter import ttk
from controllers.tikets_controller import (auto_buscar_incidencia,
                                           guardar_tiket, busco_tiket,
                                           actualizar_tiket,
                                           elimina_tiket,
                                           cargar_tikets,
                                           filtrar_tiket,
                                           seleccionar_tiket
)

def ventana_tickets(master):
    ventana = tk.Toplevel(master)
    ventana.title("gestion de tickets")
    ventana.geometry("900x500")
    ventana.resizable(False,False)
    
    
    
    #CAMPOS DE INGRESO DE DATOS
    frame_form=tk.Frame(ventana, padx=10, pady=10)
    frame_form.pack(fill="x")
    
    
    tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_id= tk.Entry(frame_form, width=10, state="disabled")
    entry_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID Incidencia:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_id_incidencia= tk.Entry(frame_form, width=10)
    entry_id_incidencia.grid(row=1, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID Empleado:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_id_empleado= tk.Entry(frame_form, width=10)
    entry_id_empleado.grid(row=2, column=1, padx=5, pady=5, sticky="w")
    
    entry_id_incidencia.bind("<Return>", lambda event:auto_buscar_incidencia(
        event, 
        entry_id_incidencia, 
        entry_id_empleado,
        entry_solicitante, 
        entry_descripcion, 
        entry_categoria,
        entry_prioridad, 
        entry_asignado,
        entry_estado
    ))

    tk.Label(frame_form, text="Solicitante:").grid(row=3,column=0, padx=5, pady=5, sticky="e")
    entry_solicitante= tk.Entry(frame_form, width=30)
    entry_solicitante.grid(row=3, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Descripcion:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry_descripcion= tk.Entry(frame_form, width=30)
    entry_descripcion.grid(row=4, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Categoria:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
    entry_categoria=tk.Entry(frame_form, width=30)
    entry_categoria.grid(row=5, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Prioridad:").grid(row=6, column=0, padx=5, pady=5, sticky="e")
    entry_prioridad= tk.Entry(frame_form, width=30)
    entry_prioridad.grid(row=6, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Asignado:").grid(row=7, column=0, padx=5, pady=5, sticky="e")
    entry_asignado=tk.Entry(frame_form,width=30)
    entry_asignado.grid(row=7,column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Estado:").grid(row=8, column=0, padx=5, pady=5, sticky="e")
    entry_estado=tk.Entry(frame_form,width=30)
    entry_estado.grid(row=8,column=1, padx=5, pady=5, sticky="w")
    
    #BOTONES
    frame_botones=tk.Frame(ventana, padx=10, pady=10)
    frame_botones.pack(fill="x")
    
    btn_guardar=tk.Button(
        frame_botones,
        text="Guardar",
        width=13,
        command=lambda:guardar_tiket( entry_id_incidencia, 
                                      entry_id_empleado,   
                                      entry_solicitante,   
                                      entry_descripcion,   
                                     entry_categoria,     
                                     entry_prioridad,     
                                      entry_asignado,      
                                      entry_estado,        
                                    tree )       
    )    
    btn_guardar.grid(row=0, column=0, padx=5, pady=5)
    
    btn_buscar=tk.Button(
        frame_botones,
        text="Buscar",
        width=13,
        command=lambda:filtrar_tiket(
                                   entry_id_incidencia, 
                                   entry_id_empleado,
                                   entry_solicitante,
                                   entry_descripcion,
                                   entry_categoria,
                                   entry_prioridad,
                                   entry_asignado,
                                   entry_estado, 
                                   tree)
    )    
    btn_buscar.grid(row=0, column=1, padx=5, pady=5)
    
    btn_actualizar=tk.Button(
        frame_botones,
        text="Actualizar",
        width=13,
        command=lambda:actualizar_tiket(entry_id,
                                        entry_categoria,
                                        entry_prioridad,
                                        entry_asignado, 
                                        entry_estado,
                                        tree)
    )    
    btn_actualizar.grid(row=0, column=2, padx=5, pady=5)
    
    btn_eliminar=tk.Button(
        frame_botones,
        text="eliminar",
        width=13,
        command=lambda:elimina_tiket(entry_id,tree )
)    
    btn_eliminar.grid(row=0, column=3, padx=5, pady=5)
    
    
    
    # TABLA
    frame_tabla=tk.Frame(ventana, padx=10, pady=10)
    frame_tabla.pack(fill="both", expand=True)
    
    tree=ttk.Treeview(
        frame_tabla,
        columns=("ID", "ID Incidencia","ID Solicitante","Solicitante", "Descripcion", "Categoria", "Prioridad","Asignado", "Estado"),
        show="headings"
    )
    
    tree.heading("ID", text="ID", anchor="center")
    tree.heading("ID Incidencia", text="ID Incidencia", anchor="center")
    tree.heading("ID Solicitante", text="ID Solicitante", anchor="center")
    tree.heading("Solicitante", text="Solicitante", anchor="center")
    tree.heading("Descripcion", text="Descripcion", anchor="center")
    tree.heading("Categoria", text="Categoria", anchor="center")
    tree.heading("Prioridad", text="Prioridad", anchor="center")
    tree.heading("Asignado", text="Asignado", anchor="center")
    tree.heading("Estado", text="Estado", anchor="center")
    
    tree.column("ID", width=60, anchor="center")
    tree.column("ID Incidencia", width=60, anchor="center")
    tree.column("ID Solicitante", width=60, anchor="center")
    tree.column("Solicitante", width=80, anchor="center")
    tree.column("Descripcion", width=100, anchor="center")
    tree.column("Categoria", width=80, anchor="center")
    tree.column("Prioridad", width=80, anchor="center")
    tree.column("Asignado", width=80, anchor="center")
    tree.column("Estado", width=60, anchor="center")
    
    tree.pack(fill="both", expand=True)
    cargar_tikets(tree)
    
    tree.bind(
        "<<TreeviewSelect>>",
        lambda event:seleccionar_tiket(event,
                                entry_id, 
                                entry_id_incidencia, 
                                entry_id_empleado,
                                entry_solicitante,
                                entry_descripcion, 
                                entry_categoria,
                                entry_prioridad,
                                entry_asignado, 
                                entry_estado, 
                                tree,
            )
    )
    