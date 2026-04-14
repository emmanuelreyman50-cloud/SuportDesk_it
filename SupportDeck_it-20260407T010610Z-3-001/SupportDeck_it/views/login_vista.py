import tkinter as tk
from tkinter import messagebox
from controllers.login_controller import login_controller
from views.supportdeck_it_vista import ventana_principal

def login_usuario_contraseña():
    login=tk.Tk()
    login.title("LOGIN")
    login.geometry("500x300")
    login.resizable(False,False)
    
   
    frame_form = tk.Frame(login, padx=20, pady=20)
    frame_form.pack()
    frame_form.grid_columnconfigure(0, weight=1)
    
    tk.Label(frame_form, text="Usuario:").grid(row=0, column=0, pady=5)
    entry_usuario = tk.Entry(frame_form, width=30)
    entry_usuario.grid(row=1, column=0, pady=5)

    tk.Label(frame_form, text="Contraseña:").grid(row=2, column=0, pady=5)
    entry_contraseña = tk.Entry(frame_form, width=30)
    entry_contraseña.grid(row=3, column=0, pady=5)
  
     
    
    def intentar_login():
        usuario = entry_usuario.get()
        contraseña = entry_contraseña.get()
        
        ok, mensaje, datos = login_controller(usuario, contraseña)
        
        if ok:
            messagebox.showinfo("Éxito", mensaje)
            login.withdraw()
            ventana_principal(login, datos)
        else:
            messagebox.showerror("Error", mensaje)
            
    frame_botones = tk.Frame(login, pady= 10, padx = 10)
    frame_botones.pack()         
    
    btn_ingresar = tk.Button(
        frame_botones,
        text="Ingresar",
        width=15,
        command=intentar_login
    )
    btn_ingresar.grid()
    
    login.mainloop()
    
    