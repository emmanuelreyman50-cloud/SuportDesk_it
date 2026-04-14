from Config.SupportDeck_it import get_connector

def ingresar(usuario, contraseña):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar con la base de datos.", None
    if not usuario or not contraseña:
        return False, "Todos los campos son obligatorios", None
    try:
        cursor = connection.cursor()
        sql = """
        SELECT id_Usuario, usuario, contraseña
        FROM usuario
        WHERE usuario = %s AND contraseña = %s
        """
        cursor.execute(sql,(usuario, contraseña))
        datos = cursor.fetchone()
        
        if datos:

            # 🔥 DEFINICIÓN DE ROL SIN COLUMNA EN BD
            rol = "admin" if datos[1] == "admin" else "tecnico"

            return True, "Login correcto", {
                "id_Usuario": datos[0],
                "usuario": datos[1],
                "rol": rol
            }

        return False, "Usuario o contraseña incorrectos", None

    
    except Exception as e:
        return False, f"Error: {str(e)}", None
    
    finally:
        if 'cursor' in locals():
            cursor.close()
        if connection:
            connection.close()