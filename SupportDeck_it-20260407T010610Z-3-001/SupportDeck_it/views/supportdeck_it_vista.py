import tkinter as tk
from tkinter import messagebox
from views.usuario_vista import abir_ventana_usuarios
from views.empleado_solicitantes_vista import empleados_solicitantes_lista
from views.tecnico_vista import tecnico_lista
from views.categoria_incidencia_vista import ventana_categorias_incidencias
from views.tickes_vista import ventana_tickets
from views.interacciones_vista import interacciones_menu


def ventana_principal(parent,datos):
    ventana = tk.Toplevel(parent)
    ventana.title("SupportDeck It")
    ventana.geometry("480x400")
    ventana.resizable(False,False)
    
    rol = datos["rol"]
    barra_menu = tk.Menu(ventana)

    # USUARIOS (solo admin)
    if rol == "admin":
        menu_gestion_usuarios = tk.Menu(barra_menu, tearoff=0)
        menu_gestion_usuarios.add_command(
            label="Gestión de Usuarios",
            command=lambda: abir_ventana_usuarios(ventana))
        barra_menu.add_cascade(label="Usuarios", menu=menu_gestion_usuarios)
        
    #VENTANA EMPLEADO
    if rol == "admin":
        menu_gestion_empleados= tk.Menu(barra_menu, tearoff=0)
        menu_gestion_empleados.add_cascade(
                            label="Gestión de Empleados", 
                            command=lambda:empleados_solicitantes_lista(ventana))
        barra_menu.add_cascade(label="Empleados", menu=menu_gestion_empleados)
    
    #VENTANA TECNICOS
    menu_gestion_tecnicos= tk.Menu(barra_menu, tearoff=0)
    menu_gestion_tecnicos.add_cascade(
                            label="Gestión de Técnicos", 
                            command=lambda:tecnico_lista(ventana))
    barra_menu.add_cascade(label="Tecnicos", menu=menu_gestion_tecnicos)
    
    #VENTANA INCIDENCIAS
    menu_categoria_incidencia= tk.Menu(barra_menu,tearoff=0)
    menu_categoria_incidencia.add_cascade(label="categorias de incidencias",
                           command=lambda:ventana_categorias_incidencias(ventana))
    barra_menu.add_cascade(label="Incidencias", menu=menu_categoria_incidencia)
    
    #VENTANA TICKETS
    menu_tikets=tk.Menu(barra_menu, tearoff=0)
    menu_tikets.add_cascade(label="Gestion de tikets",
                           command=lambda:ventana_tickets(ventana))
    barra_menu.add_cascade(label="Tikets", menu=menu_tikets)
    
    #VENTANA INTERVENCIONES
    menu_intervenciones=tk.Menu(barra_menu, tearoff=0)
    menu_intervenciones.add_cascade(label="gestion de intervenciones",
                           command=lambda:interacciones_menu(ventana))
    barra_menu.add_cascade(label="Intervenciones", menu=menu_intervenciones)
     
    ventana.config(menu=barra_menu)
    
    return ventana