import tkinter as tk
from tkinter import ttk
from controllers.tecino_controller import(guardar_tecnico, 
                                          cargar_tecnico,
                                          seleccionar_tecnico_tabla,
                                          filtrar_empleado,
                                          actualizar_tecnico,
                                          eliminando_tecnico
                                          )


def tecnico_lista(master):
    ventana = tk.Toplevel(master)
    ventana.title("Tecnicos")
    ventana.geometry("700x500")
    ventana.resizable(False, False)
    
    frame_form= tk.Frame(ventana, padx=10, pady=10)
    frame_form.pack(fill="x")
    
    tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_id= tk.Entry(frame_form, width=10, state="readonly")
    entry_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Nombre:").grid(row=1,column=0, padx=5, pady=5, sticky="e")
    entry_nombre= tk.Entry(frame_form, width=30)
    entry_nombre.grid(row=1, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Especialidad:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_especialidad= tk.Entry(frame_form, width=30)
    entry_especialidad.grid(row=2, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Numero de telefono:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry_numero_telefono= tk.Entry(frame_form, width=30)
    entry_numero_telefono.grid(row=3, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Correo:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry_correo=tk.Entry(frame_form, width=30)
    entry_correo.grid(row=4, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Estado:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
    entry_estado=tk.Entry(frame_form,width=30)
    entry_estado.grid(row=5,column=1, padx=5, pady=5, sticky="w")
    
    frame_botones=tk.Frame(ventana, padx=10, pady=10)
    frame_botones.pack(fill="x")
    
    btn_agregar=tk.Button(
        frame_botones,
        text="agregar",
        width=15,
        command=lambda:guardar_tecnico(entry_nombre, 
                                       entry_especialidad, 
                                       entry_numero_telefono,
                                       entry_correo, 
                                       entry_estado,
                                       tree)
    )
    btn_agregar.grid(row=0, column=0, padx=5, pady=5)
    
    btn_buscar=tk.Button(
        frame_botones,
        text="Buscar",
        width=15,
        command=lambda:filtrar_empleado( entry_nombre,
                          entry_especialidad,
                          entry_numero_telefono,
                          entry_correo,
                          entry_estado,
                          tree)
        
    )
    btn_buscar.grid(row=0, column=1, padx=5, pady=5)
    
    btn_actualizar=tk.Button(
        frame_botones,
        text="Actualizar",
        width=15,
        command=lambda:actualizar_tecnico(entry_id, 
                          entry_nombre,
                          entry_especialidad,
                          entry_numero_telefono,
                          entry_correo,
                          entry_estado,
                          tree)
    )
    btn_actualizar.grid(row=0, column=2, padx=5, pady=5)
    
    btn_eliminar=tk.Button(
        frame_botones,
        text="Eliminar",
        width=15,
        command=lambda:eliminando_tecnico(entry_id,tree)
        
    )
    btn_eliminar.grid(row=0, column=3, padx=5, pady=5)
    
    frame_tabla=tk.Frame(ventana, padx=10, pady=10)
    frame_tabla.pack(fill="both", expand=True)
    
    tree= ttk.Treeview(
        frame_tabla,
        columns=("ID", "Nombre", "Especialidad", "Numero de telefono", "Correo", "Estado"),
        show="headings"
    )

    tree.heading("ID", text="ID", anchor="center")
    tree.heading("Nombre", text="Nombre", anchor="center")
    tree.heading("Especialidad", text="Especialidad", anchor="center")
    tree.heading("Numero de telefono", text="Numero de telefono", anchor="center")
    tree.heading("Correo", text="Correo", anchor="center")
    tree.heading("Estado", text="Estado", anchor="center")

    tree.column("ID", width=60, anchor="center")
    tree.column("Nombre", width=120, anchor="center")
    tree.column("Especialidad", width=100, anchor="center")
    tree.column("Numero de telefono", width=120, anchor="center")
    tree.column("Correo", width=150, anchor="center")
    tree.column("Estado", width=100, anchor="center")
    tree.pack(fill="both", expand=True)
    
    cargar_tecnico(tree)
    
    tree.bind(
        "<<TreeviewSelect>>",
        lambda event:seleccionar_tecnico_tabla(
            event, tree, entry_id, entry_nombre, entry_especialidad, entry_numero_telefono,entry_correo, entry_estado
            )
    )