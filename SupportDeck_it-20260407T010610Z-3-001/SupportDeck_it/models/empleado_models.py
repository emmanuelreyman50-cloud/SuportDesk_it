from Config.SupportDeck_it import get_connector

## AGREGAR EMPLEADO Y VERIFICAR SI YA ESTA REGISTRADO ##
def agregar_empleado( nombre, 
                     cargo,
                     num_contacto, 
                     correo):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        sql="""
        insert into empleado_solicitante( nombre, cargo, num_contacto, correo )
        values(%s,%s,%s,%s)
        """
        cursor.execute(sql,( nombre, cargo, num_contacto, correo))
        connection.commit()
        return True, "Empleados ingrasado correctamnete"
    except Exception as e:
        return False, f"Error al agregar empleado: {e}"
    finally:
        cursor.close()
        connection.close()
def verificar_existencia(nombre,
                         cargo,
                         num_contacto,
                         correo):
    connection = get_connector()
    
    if connection is None:
        return False
    
    try:
        cursor = connection.cursor()
        sql = """
        SELECT id_Empleado_solicitante
        FROM empleado_solicitante
        WHERE   nombre = %s
        AND cargo = %s
        AND num_contacto = %s
        AND correo = %s
        """
        cursor.execute(sql,( nombre, cargo, num_contacto, correo))
        resultado = cursor.fetchone()
        return resultado is not None
    
    except Exception as e: 
        print("Error al verificar empleado:",e)
        return False
    finally:
        cursor.close()
        connection.close()       

## BUSCAR EMPLEADO ##
def seleccionar_empleado(
                         nombre=None, 
                         cargo=None, 
                         num_contacto=None, 
                         correo=None,
                         ):
    connection = get_connector()
    
    if connection is None:
        return None, "Error al conectar con la base de datos."
    
    try:
        cursor= connection.cursor()
        sql="""
        select id_Empleado_solicitante, nombre, cargo, num_contacto, correo
        from empleado_solicitante
        where 1=1
        """
        valores=[]
        
        if nombre:
            sql += " and nombre like %s"
            valores.append(f"%{nombre}%")
            
        if cargo:
            sql += " and cargo like %s"
            valores.append(f"%{cargo}%")
            
        if num_contacto:
            sql += " and num_contacto like %s"
            valores.append(f"%{num_contacto}%")
            
        if correo:
            sql += " and correo like %s"
            valores.append(f"%{correo}%")
            
        cursor.execute(sql,tuple(valores))
        datos = cursor.fetchall()
        return datos
    
    except Exception as e:
        return None, f"Error al buacar empleado: {e}"
    finally:
          cursor.close()
          connection.close()

## ACTUALIZAR EMPLEADO ## 
def actualizando_empleado(id_Empleado_solicitante,
                          nombre, 
                          cargo,
                          num_contacto, 
                          correo):
    connection = get_connector()
    
    if connection is None:
        return False, "Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        valores=[]
        cambios=[]
        
        if nombre is not None:
            cambios.append("nombre=%s")
            valores.append(nombre)
            
        if cargo is not None:
            cambios.append("cargo=%s")
            valores.append(cargo)
            
        if num_contacto is not None:
            cambios.append("num_contacto=%s")
            valores.append(num_contacto)
            
        if correo is not None:
            cambios.append("correo=%s")
            valores.append(correo)
            
        if not cambios:
            return False, " no hay valores para actualizar"
        
        if not id_Empleado_solicitante:
            return False, "Se debe proporcionar el valor del ID"
        
        sql = f"UPDATE empleado_solicitante SET {', '.join(cambios)} WHERE id_Empleado_solicitante=%s"
            
        id_final = id_Empleado_solicitante[0] if isinstance(id_Empleado_solicitante, (tuple, list)) else id_Empleado_solicitante
        valores.append(id_final)
        
        cursor.execute(sql,tuple(valores))
        connection.commit()
        return True,"Empleado actualizado correctamente"
        
    except Exception as e:
        return False, f"Error al actualizar empleado:{e}"
    finally:
        cursor.close()
        connection.close()
  
## ELIMINAR EMPLEADO  ##      
def eliminar_empleado(id_Empleado_solicitante):
    connection = get_connector()
    
    if connection is None:
        return False,"Error al conectar con la base de datos."
    try:
        cursor= connection.cursor()
        sql="""
        delete from empleado_solicitante
        where id_Empleado_solicitante = %s"""
        
        cursor.execute(sql,(id_Empleado_solicitante,))
        connection.commit()
        return True,"Empleado eliminado correctamente"
    except Exception as e:
        return False, f"Error al eliminar empleado: {e}"
    finally:
        cursor.close()
        connection.close()
        
def tabla_empleado():
    connector = get_connector()
    
    if connector is None:
        return []
    
    try:
        cursor= connector.cursor()
        sql="""
        select id_Empleado_solicitante,
               nombre,
               cargo,
               num_contacto,
               correo
        from empleado_solicitante
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return  datos
    
    except Exception as e:
        print(f"Error al obtener empleado:{e}")
        return []
    finally:
        cursor.close()
        connector.close()
        
