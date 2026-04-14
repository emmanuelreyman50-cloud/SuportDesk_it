import tkinter as tk
from tkinter import ttk
from controllers.incidencia_controller import (auto_buscar_empleado,
                                               cargar_incidencias,
                                               selecionar_incidencia,
                                               guadar_incidencia,
                                               filtrar_incidencia,
                                               actualizando_incidenica,
                                               eliminando_incidencia,
                                               todos_incidencias,
                                               hardware_incidencia,
                                               software_incidencia,
                                               accesos_incidencia,
                                               red_incidencia,
                                               otros_incidencia)

def ventana_categorias_incidencias(master):
    ventana = tk.Toplevel(master)
    ventana.title("Categorias de Incidencias")
    ventana.geometry("700x500")
    ventana.resizable(False,False)
    
    frame_superior=tk.Frame(ventana)
    frame_superior.pack(fill="x", padx=10, pady=10)
    
    frame_form= tk.Frame(frame_superior)
    frame_form.pack(side="left", padx=5)
    
    tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_id = tk.Entry(frame_form, width=20, state="readonly")
    entry_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID solicitante:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_id_solicitante = tk.Entry(frame_form, width=20)
    entry_id_solicitante.grid(row=1, column=1, padx=5, pady=5, sticky="w")
    
    entry_id_solicitante.bind("<Return>", lambda event: auto_buscar_empleado(
        event,
        entry_id_solicitante,
        entry_solicitante
    ))
    
    tk.Label(frame_form, text="Solicitante:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_solicitante = tk.Entry(frame_form, width=20)
    entry_solicitante.grid(row=2, column=1, padx=5, pady=5, sticky="w")
    
    
    tk.Label(frame_form, text="Equipo:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry_equipo= tk.Entry(frame_form,width=30 )
    entry_equipo.grid(row=3, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Descripcion:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry_descripcion= tk.Entry(frame_form, width=30)
    entry_descripcion.grid(row=4, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Categoria Incidencia:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
    entry_categoria_incidencia= tk.Entry(frame_form, width=30)
    entry_categoria_incidencia.grid(row=5, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Estado:").grid(row=6, column=0, padx=5, pady=5, sticky="e")
    entry_estado=tk.Entry(frame_form, width=30)
    entry_estado.grid(row=6, column=1, padx=5, pady=5, sticky="w")
    
    
    # OPERACIONES CRUD
    frame_lado= tk.Frame(frame_superior,padx=5, pady=5)
    frame_lado.pack(side="left", fill="y")
    
    btn_agregar=tk.Button(
        frame_lado,
        text="Guardar",
        width=15,
        command=lambda:guadar_incidencia(
                                        entry_id_solicitante,
                                        entry_equipo, 
                                        entry_descripcion,
                                        entry_categoria_incidencia, 
                                        entry_estado,
                                        tree)
    )
    btn_agregar.grid(row=0, column=0, padx=5, pady=5)
    
    btn_buscar=tk.Button(
        frame_lado,
        text="Buscar",
        width=15,
        command=lambda:filtrar_incidencia(entry_id_solicitante,
                                          entry_equipo, 
                                          entry_equipo, 
                                          entry_descripcion,
                                          entry_categoria_incidencia, 
                                          entry_estado,
                                          tree)
    )
    btn_buscar.grid(row=1, column=0, padx=5, pady=5)
    
    btn_actualizar=tk.Button(
        frame_lado,
        text="Actualizar",
        width=15,
        command=lambda:actualizando_incidenica(entry_id,
                          entry_equipo,
                          entry_descripcion,
                          entry_categoria_incidencia,
                          entry_estado,
                          tree)
    )
    btn_actualizar.grid(row=2, column=0, padx=5, pady=5)
    
    btn_eliminar=tk.Button(
        frame_lado,
        text="Eliminar",
        width=15,
        command=lambda:eliminando_incidencia(entry_id,tree)
    )
    btn_eliminar.grid(row=3, column=0, padx=5, pady=5)
    
    # TIPO DE INCIDENICA
    frame_botones=tk.Frame(ventana, padx=10, pady=10)
    frame_botones.pack(fill="x")
   
    
    btn_todos=tk.Button(
        frame_botones,
        text="Todos",
        width=13,
        command=lambda:todos_incidencias(tree)
    )
    btn_todos.grid(row=0, column=0, padx=5, pady=5)
    
    btn_hardware=tk.Button(
        frame_botones,
        text="Hardware",
        width=13,
        command=lambda:hardware_incidencia(tree)
    )
    btn_hardware.grid(row=0, column=1, padx=5, pady=5)
    
    btn_software=tk.Button(
        frame_botones,
        text="Software",
        width=13,
        command=lambda:software_incidencia(tree)
    )
    btn_software.grid(row=0, column=2, padx=5, pady=5)
    
    btn_accesos=tk.Button(
        frame_botones,
        text="Accesos",
        width=13,
        command=lambda:accesos_incidencia(tree)
    )
    btn_accesos.grid(row=0, column=3, padx=5, pady=5)
    
    btn_red=tk.Button(
        frame_botones,
        text="Red",
        width=13,
        command=lambda:red_incidencia(tree)
    )
    btn_red.grid(row=0, column=4, padx=5, pady=5)
    
    btn_otros=tk.Button(
        frame_botones,
        text="Otros",
        width=13,
        command=lambda:otros_incidencia(tree))
    btn_otros.grid(row=0, column=5, padx=5, pady=5)
    
    
    #TABLA DE DATOS
    frame_tabla=tk.Frame(ventana, padx=10, pady=10)
    frame_tabla.pack(fill="both", expand=True)
    
    tree= ttk.Treeview(
        frame_tabla,
        columns=("ID","ID Solicitante","Solicitante", "Equipo", "Descripcion", "Categoria Incidencia", "Estado"),
        show="headings"
    )
    
    tree.heading("ID", text="ID", anchor="center")
    tree.heading("ID Solicitante", text="ID Solicitante", anchor="center")
    tree.heading("Solicitante", text="Solicitante", anchor="center")
    tree.heading("Equipo", text="Equipo", anchor="center")
    tree.heading("Descripcion", text="Descripcion", anchor="center")
    tree.heading("Categoria Incidencia", text="Categoria Incidencia", anchor="center")
    tree.heading("Estado", text="Estado", anchor="center")
    
    tree.column("ID", width=30, anchor="center")
    tree.column("ID Solicitante", width=60, anchor="center")
    tree.column("Solicitante", width=150, anchor="center")
    tree.column("Equipo", width=60, anchor="center")
    tree.column("Descripcion", width=150, anchor="center")
    tree.column("Categoria Incidencia", width=150, anchor="center")
    tree.column("Estado", width=80, anchor="center")
    
    tree.pack(fill="both", expand=True)
    cargar_incidencias(tree)
    
    # PARA SELECIONAR DESDE LA TABLA
    tree.bind(
        "<<TreeviewSelect>>",
        lambda event:selecionar_incidencia(
                                         event,
                                         
                                         entry_id,
                                         entry_id_solicitante,
                                         entry_solicitante, 
                                         entry_equipo,
                                         entry_descripcion, 
                                         entry_categoria_incidencia,
                                         entry_estado,
                                         tree
            )
    )