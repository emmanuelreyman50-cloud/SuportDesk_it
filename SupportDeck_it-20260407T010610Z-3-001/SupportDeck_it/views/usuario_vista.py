import tkinter as tk
from tkinter import ttk
from controllers.usuario_controller import (auto_rellenar,
                                            cargar_usuarios,
                                            selecionar_usuario,
                                            guardar_usuario,
                                            filtrar_incidencia,
                                            usuario_actualizado,
                                            usuario_eliminado)

def abir_ventana_usuarios(master):
    ventana = tk.Toplevel(master)
    ventana.title("gestion de usuarios")
    ventana.geometry("700x500")
    ventana.resizable(False,False)
    
    frame_form = tk.Frame(ventana, padx=10, pady=10)
    frame_form.pack(fill="x")
    
    tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_id = tk.Entry(frame_form, width=10, state="readonly")
    entry_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID Tecnico:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_id_tecnico = tk.Entry(frame_form, width=10)
    entry_id_tecnico.grid(row=1, column=1, padx=5, pady=5, sticky="w")
     
    entry_id_tecnico.bind("<Return>", lambda event: auto_rellenar(
        event,
        entry_id_tecnico,
        entry_nombre,
        entry_especialidad,
        entry_correo,
        entry_usuario,
        entry_contraseña
    ))
     
    tk.Label(frame_form, text="Nombre:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_nombre = tk.Entry(frame_form, width=30)
    entry_nombre.grid(row=2, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Especialidad:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry_especialidad = tk.Entry(frame_form, width=30)
    entry_especialidad.grid(row=3, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Correo:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry_correo = tk.Entry(frame_form, width=30)
    entry_correo.grid(row=4, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Usuario:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
    entry_usuario = tk.Entry(frame_form, width=30)
    entry_usuario.grid(row=5, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Contraseña:").grid(row=6, column=0, padx=5, pady=5, sticky="e")
    entry_contraseña = tk.Entry(frame_form, width=30)
    entry_contraseña.grid(row=6, column=1, padx=5, pady=5, sticky="w")
    
    frame_botones = tk.Frame(ventana, padx=10, pady=10)
    frame_botones.pack(fill="x")
    
    btn_agregar = tk.Button(
        frame_botones,
        text="Agregar",
        width=15,
        command=lambda:guardar_usuario(entry_usuario, entry_contraseña,entry_id_tecnico, tree)
    )
    btn_agregar.grid(row=0, column=0, padx=5, pady=5)
    
    btn_buscar = tk.Button(
        frame_botones,
        text="Buscar",
        width=15,
        command=lambda:filtrar_incidencia( entry_id,
                                          entry_id_tecnico,
                                          entry_nombre,
                                          entry_correo,
                                          entry_especialidad, 
                                          entry_usuario, 
                                          entry_contraseña,
                                          tree)
    )
    btn_buscar.grid(row=0, column=2, padx=5, pady=5)
    
    btn_actualizar = tk.Button(
        frame_botones,
        text="Actualizar",
        width=15,
        command=lambda:usuario_actualizado( entry_id,
                                          entry_usuario, 
                                          entry_contraseña,
                                          tree)
    )
    btn_actualizar.grid(row=0, column=3, padx=5, pady=5)
    
    btn_eliminar = tk.Button(
        frame_botones,
        text="Eliminar",
        width=15,
        command=lambda:usuario_eliminado(entry_id, tree)
        
    )
    btn_eliminar.grid(row=0, column=4, padx=5, pady=5)
    
    frame_tabla= tk.Frame(ventana,padx=10, pady=10)
    frame_tabla.pack(fill="both", expand=True)
    
    tree = ttk.Treeview(
        frame_tabla,
        columns=("ID", "ID Tecnico", "Nombre", "Correo", "Cargo","Usuario","Contraseña"),
        show="headings"
    )
    tree.heading("ID", text="ID", anchor="center") 
    tree.heading("ID Tecnico", text="ID Tecnico", anchor="center") 
    tree.heading("Nombre", text="Nombre", anchor="center")
    tree.heading("Correo", text="Correo", anchor="center")
    tree.heading("Cargo", text="Cargo", anchor="center")
    tree.heading("Usuario", text="Usuario", anchor="center")
    tree.heading("Contraseña", text="Contraseña", anchor="center")
    
    tree.column("ID", width=20, anchor="center")
    tree.column("ID Tecnico", width=50, anchor="center")
    tree.column("Nombre", width=80, anchor="center")
    tree.column("Correo", width=100, anchor="center")
    tree.column("Cargo", width=90, anchor="center")
    tree.column("Usuario", width=80, anchor="center")
    tree.column("Contraseña", width=80, anchor="center")

    tree.pack(fill="both", expand=True)
    cargar_usuarios(tree)
    tree.bind(
        "<<TreeviewSelect>>",
        lambda event:selecionar_usuario(
            event, 
            entry_id,
            entry_id_tecnico,
            entry_nombre, 
            entry_correo,
            entry_especialidad,
            entry_usuario, 
            entry_contraseña,
            tree
            )
    )
   