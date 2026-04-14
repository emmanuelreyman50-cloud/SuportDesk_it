from Config.SupportDeck_it import get_connector
## GUARDAR Y VERIFICAR ## 
def agregar_tecnico(nombre,especialidad, num_contacto,correo,estado):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        sql="""
        insert into tecnico(nombre, especialidad, num_contacto,correo, estado)
        values(%s,%s,%s,%s,%s)
        """
        cursor.execute(sql,( nombre,especialidad,num_contacto,correo,  estado))
        connection.commit()
        return True, "Tecino agregado exitosamente."
    except Exception as e:
        return False, f"Error al agregar tecnico: {e}"
    finally:
        cursor.close()
        connection.close()
def verificar_existencia(nombre,especialidad,correo, num_contacto,estado):
    connector = get_connector()
    
    if connector is None:
        return False
    
    try:
        cursor = connector.cursor()
        sql = """
        SELECT id_Tecnico
        FROM tecnico
        WHERE nombre = %s
        AND especialidad = %s
        AND correo = %s
        AND num_contacto = %s
        AND estado = %s
        """
        cursor.execute(sql,(nombre, especialidad, correo, num_contacto, estado))
        resultado = cursor.fetchone()
        return resultado is not None
    
    except Exception as e:
        print("Error al verificar empleado: ",e)
        return False
    finally:
        cursor.close()
        connector.close()
        
## BUSCAR
def seleccionar_tecnico(nombre = None,
                        especialidad = None,
                        num_contacto = None,
                        correo = None,
                        estado= None ):
    connection = get_connector()
    
    if connection is None:
        return None, "Error al conectar con la base de datos."
    
    try:
        cursor= connection.cursor()
        sql="""
        select id_Tecnico, nombre, especialidad, num_contacto, correo, estado
        from tecnico
        where 1=1
        """
        valores=[]
        
        if nombre:
            sql += " and nombre like %s"
            valores.append(f"%{nombre}%")
            
        if especialidad:
            sql += " and cargo like %s"
            valores.append(f"%{especialidad}%")
        
        if correo:
            sql += " and correo like %s"
            valores.append(f"%{correo}%")
            
        if num_contacto:
            sql += " and num_contacto like %s"
            valores.append(f"%{num_contacto}%")
            
        if estado:
            sql += " and correo like %s"
            valores.append(f"%{estado}%")
        
        cursor.execute(sql,tuple(valores))
        datos = cursor.fetchall()
        return datos
    
    except Exception as e:
        return None, f"Error al buacar tecnico: {e}"
    finally:
        cursor.close()
        connection.close()
        
## ACTIALIZAR TECNICO ##
def actualizar_Tecnico(id_Tecnico, 
                       nombre, 
                       especialidad,
                       correo, 
                       num_contacto,
                       estado):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        valores = []
        cambios = []
        sql="""
        update tecnico set 
        """
        if nombre is not None:
            cambios.append("nombre=%s")
            valores.append(nombre)
        
        if correo is not None:
            cambios.append("correo=%s")
            valores.append(correo)
        
        if num_contacto is not None:
            cambios.append("num_contacto =%s")
            valores.append(num_contacto)
            
        if especialidad is not None:
            cambios.append("especialidad=%s")
            valores.append(especialidad)
        
        if estado is not None:
            cambios.append("estado=%s")
            valores.append(estado)
        
        if not cambios:
            return False, " no hay valores para actualizar"
        
        if not id_Tecnico:
            return False, "Se debe proporcionar el valor del ID"
            
        sql = f"UPDATE tecnico SET {', '.join(cambios)} WHERE id_Tecnico=%s"    
        
        id_final = id_Tecnico[0] if isinstance(id_Tecnico, (tuple, list)) else id_Tecnico
        valores.append(id_final)
        
        cursor.execute(sql,tuple(valores))
        connection.commit()
        return True,"Tecnico actualizado correctamente"
        
    except Exception as e:
        return False, f"Error al actualizar tecnico:{e}"
    finally:
        cursor.close()
        connection.close()
        
def elimiar_tecnico(id_Tecnico):
    connection = get_connector()
    
    if connection is None:
        return False,"Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        sql="""
        delete from tecnico
        where id_Tecnico=%s"""
        
        cursor.execute(sql,(id_Tecnico,))
        connection.commit()
        return True,"Tecnico eliminado correctamente"
    except Exception as e:
        return False, f"Error al eliminar tecnico: {e}"
    finally:
        cursor.close()
        connection.close()

def tabla_tecnico():
    connector = get_connector()
    
    if connector is None:
        return []
    
    try:
        cursor = connector.cursor()
        sql = """
        SELECT id_Tecnico,
                nombre,
                especialidad, 
                correo,
                num_contacto, 
                estado
        FROM tecnico
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return datos
    
    except Exception as e:
        print(f"Error al obtener tecnico")
        return []
    finally:
        cursor.close()
        connector.close()            