from models.login_model import ingresar

def login_controller(nombre, contraseña):
    
    
    if not nombre or not contraseña:
        return False, "Todos los campos son obligatorios", None
    
    ok, mensaje, datos = ingresar(nombre, contraseña)
    
    if ok:
        rol = datos["rol"]  # 👈 aquí sacas el rol

        return True, mensaje, {
            "usuario": datos["usuario"],
            "rol": rol,
            "id": datos["id_Usuario"]
        }
        
    else:
        return False, mensaje, None