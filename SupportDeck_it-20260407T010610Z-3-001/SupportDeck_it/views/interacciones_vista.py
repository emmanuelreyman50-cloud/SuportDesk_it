import tkinter as tk
from tkinter import ttk
from controllers.interacciones_controllers import (completado_auto,
                                                   cargar_interacciones,
                                                   guardar_interacciones,
                                                   filtrar_interacciones)

def interacciones_menu(master):
    ventana = tk.Toplevel(master)
    ventana.title("Interacciones")
    ventana.geometry("700x500")
    ventana.resizable(False, False)
    
    # ACCESOS #
    frame_form= tk.Frame(ventana, padx=10, pady=10)
    frame_form.pack(fill="x")
    
    tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_id= tk.Entry(frame_form, width=10, state="readonly")
    entry_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID Ticket:").grid(row=1,column=0, padx=5, pady=5, sticky="e")
    entry_id_tiket= tk.Entry(frame_form, width=30)
    entry_id_tiket.grid(row=1, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="ID Tecnico:").grid(row=2,column=0, padx=5, pady=5, sticky="e")
    entry_id_tecnico= tk.Entry(frame_form, width=30)
    entry_id_tecnico.grid(row=2, column=1, padx=5, pady=5, sticky="w")
    
    entry_id_tiket.bind("<Return>", lambda event:completado_auto(
        event,
        entry_id_tiket,
        entry_id_tecnico,
        entry_tecnico, 
        
    ))
    tk.Label(frame_form, text="Tecnico:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry_tecnico= tk.Entry(frame_form, width=30)
    entry_tecnico.grid(row=3, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Descripcion:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry_descripcion= tk.Entry(frame_form, width=30)
    entry_descripcion.grid(row=4, column=1, padx=5, pady=5, sticky="w")
    
    tk.Label(frame_form, text="Fecha:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
    entry_fecha= tk.Entry(frame_form, width=30)
    entry_fecha.grid(row=5, column=1, padx=5, pady=5, sticky="w")
    
    # BOTONES #
    
    frame_botones = tk.Frame(ventana, padx=10, pady=10)
    frame_botones.pack(fill="x")
    
    btn_agregar=tk.Button(
        frame_botones,
        text="Agregar",
        width=15,
        command=lambda:guardar_interacciones(entry_id_tiket,
                                             entry_id_tecnico,
                                             entry_descripcion,
                                             entry_fecha,
                                             tree)
        
    )
    btn_agregar.grid(row=0, column=0, padx=5, pady=5)
    
    btn_buscar=tk.Button(
        frame_botones,
        text="Buscar",
        width=15,
        command=lambda:filtrar_interacciones(
                        entry_id,
                        entry_id_tiket,
                        entry_id_tecnico,
                        entry_tecnico,                
                        entry_descripcion,
                        entry_fecha,
                        tree)
        
    )
    btn_buscar.grid(row=0, column=2, padx=5, pady=5)
    
    frame_tabla=tk.Frame(ventana, padx=10, pady=10)
    frame_tabla.pack(fill="both", expand=True)
    
    tree=ttk.Treeview(
        frame_tabla,
        columns=("ID", "ID Ticket","ID Tecnico","Tecnico", "Descripcion", "Fecha"),
        show= "headings"
    )
    
    tree.heading("ID", text="ID", anchor="center")
    tree.heading("ID Ticket", text="ID Ticket", anchor="center")
    tree.heading("ID Tecnico", text="ID Tecnico", anchor="center")
    tree.heading("Tecnico", text="Tecnico", anchor="center")
    tree.heading("Descripcion", text="Descripcion", anchor="center")
    tree.heading("Fecha", text="Fecha", anchor="center")
    
    tree.column("ID", width=60, anchor="center")
    tree.column("ID Ticket", width=60, anchor="center")
    tree.column("ID Tecnico", width=60, anchor="center")
    tree.column("Tecnico", width=100, anchor="center")
    tree.column("Descripcion", width=150, anchor="center")
    tree.column("Fecha", width=100, anchor="center")
    
    tree.pack(fill="both", expand=True)
    
    cargar_interacciones(tree)