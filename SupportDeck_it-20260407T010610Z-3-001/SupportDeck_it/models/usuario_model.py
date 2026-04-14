from Config.SupportDeck_it import get_connector

## AUTO-COMLETADO ##
def auto_completado(id_Tecnico):
    conexion = get_connector()
    
    if not conexion:
        return False, " Error de conexion", None
    
    try:
        cursor = conexion.cursor()
        sql = """
        SELECT t.id_Tecnico,
               t.nombre,
               t.especialidad,
               t.correo,
               u.usuario,
               u.contraseña
        FROM tecnico t
        LEFT JOIN usuario u
        ON t.id_Tecnico = u.Tecnico_id_Tecnico
        WHERE id_Tecnico = %s
        """
        cursor.execute(sql,(id_Tecnico,))
        resultado = cursor.fetchone()
        if resultado :
            return True, "Tecnico encontrado.",resultado
        else: 
            return False, "No se encontro Tecnico", None
    except Exception as e:
        return False, f"Error al buscar Tecnico,"
    finally:
        conexion.close()
       
## TABLA ##
def tabla_usuario():
    connector = get_connector()
    
    if connector is None:
        return []
    
    try:
        cursor = connector.cursor()
        sql = """
        SELECT DISTINCT 
               us.id_Usuario,
               t.id_Tecnico,
               t.nombre,
               t.correo,
               t.especialidad,
               us.usuario,
               us.contraseña
        FROM tecnico t
        INNER JOIN usuario us
        ON t.id_Tecnico = us.Tecnico_id_Tecnico""" 
        cursor.execute(sql)
        datos = cursor.fetchall()
        return datos
    except Exception as e:
        print("Error al obtener incidencia: ", e)
        return[]
    finally:
        cursor.close()
        connector.close()

## AGREGAR ##
def agregar_usuario(usuario, contraseña, Tecnico_id_Tecnico):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar con la base de datos."
    
    try:
        cursor = connector.cursor()
        sql = """
        INSERT INTO  usuario (usuario, contraseña, Tecnico_id_Tecnico)
        VALUES(%s,%s,%s)
        """
        cursor.execute(sql,(usuario, contraseña,Tecnico_id_Tecnico))
        connector.commit()
        return True, "Exito el usuario ha sido vinculado."
    except Exception as e:
        return False, f"No se pudo agregar: {str(e)}"
    finally:
        cursor.close()
        connector.close()
 
## BUSCAR ##
def buscar_usuario(id_Usuario = None,
               id_Tecnico = None,
               nombre = None,
               correo = None,
               especialidad  = None,
               usuario = None,
               contraseña = None):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar base de datos."
    try:
        cursor = connector.cursor()
        sql = """
        SELECT us.id_Usuario,
               t.id_Tecnico,
               t.nombre,
               t.correo,
               t.especialidad,
               us.usuario,
               us.contraseña
        FROM tecnico t
        INNER JOIN usuario us
        ON t.id_Tecnico = us.Tecnico_id_Tecnico
        WHERE 1=1
        """
        valores = []
        
        if id_Usuario:
            sql+=" and us.id_Usuario like %s"
            valores.append(f"%{id_Usuario}%")
        
        if id_Tecnico:
            sql+=" and t.id_Tecnico like %s"
            valores.append(f"%{id_Tecnico}%")
            
        if nombre:
            sql+=" and t.nombre like %s"
            valores.append(f"%{nombre}%")
        
        if correo:
            sql+=" and t.correo like %s"
            valores.append(f"%{correo}%")
            
        if especialidad:
            sql+=" and t.especialidad like %s"
            valores.append(f"%{especialidad}%")
            
        if usuario:
            sql+=" and us.usuario like %s"
            valores.append(f"%{usuario}%")
            
        if contraseña:
            sql+=" and us.contraseña like %s" 
            valores.append(f"%{contraseña}%") 
            
        cursor.execute(sql,tuple(valores))
        datos= cursor.fetchall()
        return datos
    
    except Exception as e:
        print(f"Error al buscar Usuario:{e}")
        return[]
    
    finally:
        cursor.close()
        connector.close()          

## ACTUALIZAR ##
def actualizar_usuario(id_Usuario,
                       usuario,
                       contraseña
    ):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar con la base de datos."
    
    try:
        cursor = connector.cursor()
        sql = """
        UPDATE usuario SET
        """
        valores =[]
        
        if usuario is not None:
            sql += " usuario=%s,"
            valores.append(usuario)
            
        if contraseña is not None:
            sql += " contraseña=%s,"
            valores.append(contraseña)
        sql = sql.rstrip(", ") 
         
        if not id_Usuario:
            return False, "Se debe proporcionar el valor del ID"
        
        if not valores:
            return False, " No hay valores para actualizar"
        
        if id_Usuario:
            sql += " where id_Usuario=%s"
            valores.append(id_Usuario)
        
        cursor.execute(sql,tuple(valores))
        connector.commit()
        return True, "Usuario actualizado correctamente"
    except Exception as e:
        return False, f"Error al actualizar el usuario: {e}"
    finally:
        cursor.close()
        connector.close()
                
def verificar_id_tecnico(id_Tecnico):
    connection = get_connector()
    
    if connection is None:
        return False
    
    try:
        cursor= connection.cursor()
        sql = """ 
        SELECT id_Tecnico FROM tecnico WHERE id_Tecnico = %s """
        cursor.execute(sql,(id_Tecnico,))
        resultado = cursor.fetchone()
        
        return resultado is not None
    except Exception as e:
        print("Error al verificar el tecnico:", e)
        return False
    finally:
        cursor.close()
        connection.close()

## ELIMINAR ##
def eliminar_usuario(id_Usuario):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar la base de datos." 
    
    if not id_Usuario:
           return False, "Se debe colocar en valor del ID"
    try:
        cursor= connection.cursor()
        sql="""
        DELETE FROM usuario
        WHERE id_usuario = %s"""
        cursor.execute(sql, (id_Usuario,))
        connection.commit()
        return True, "Usuario Eliminado"
    except Exception as e:
        return False, f"Error al eliinar usuario:{e}"
    finally:
        cursor.close()
        connection.close()
        
        