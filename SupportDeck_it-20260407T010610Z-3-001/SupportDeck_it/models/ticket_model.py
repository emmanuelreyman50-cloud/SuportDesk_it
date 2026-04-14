from Config.SupportDeck_it import get_connector

## AUTO COMPLETADO
def buscar_incidencia_con_empleado(id_incidencia):
    
    conexion = get_connector()
    if not conexion:
        return False, "Error de conexión", None
    try:
        cursor = conexion.cursor()
        sql = """
            SELECT  i.id_categoria_incidencia,
                    e.id_Empleado_solicitante,
                    e.nombre,
                    i.Descripcion,
                    i.nombre_incidencia,
                    t.prioridad,
                    t.asignado,
                    i.estado
            FROM categorias_incidencia i
            LEFT JOIN empleado_solicitante e 
            ON i.Empleado_solicitante_id_Empleado_solicitante = e.id_Empleado_solicitante
            LEFT JOIN tiket t 
            ON i.id_categoria_incidencia=t.Categorias_incidencia_id_categoria_incidencia
            WHERE i.id_categoria_incidencia = %s
        """
        cursor.execute(sql,(id_incidencia,))
        resultado = cursor.fetchone()
        if resultado:
            return True, "Incidencia encontrada", resultado
        else:
            return False, "No se encontró la incidencia", None
    except Exception as e:
        return False, f"Error al buscar incidencia: {e}", None
    finally:
        conexion.close()
        
# AGREGAR CATEGORIA
def agregar_ticket(Categorias_incidencia_id_categoria_incidencia,
                   Empleado_solicitante_id_Empleado_solicitante, 
                   descripcion,
                   prioridad,
                   asignado):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar con la base de datos"
    
    try:
        cursor= connector.cursor()
        sql ="""
        insert into tiket (Categorias_incidencia_id_categoria_incidencia, Empleado_solicitante_id_Empleado_solicitante, descripcion, prioridad, asignado)
        values (%s,%s,%s,%s,%s)
        """
        cursor.execute(sql,(Categorias_incidencia_id_categoria_incidencia, Empleado_solicitante_id_Empleado_solicitante, descripcion, prioridad,asignado))
        connector.commit()
        return True, "Se ingreso el tiket correctamente"
    except Exception as e:
        return False, f"Error al ingresar ticket {e} "
    finally:
        cursor.close()
        connector.close()
def verificar_id_incidencia(Categorias_incidencia_id_categoria_incidencia):
    connection = get_connector()
   
    if connection is None:
        return False
    
    try:
        cursor = connection.cursor(buffered=True)
        sql = "SELECT Categorias_incidencia_id_categoria_incidencia FROM tiket WHERE Categorias_incidencia_id_categoria_incidencia = %s"
        cursor.execute(sql, (Categorias_incidencia_id_categoria_incidencia,))
        resultado = cursor.fetchone()
        
        return resultado is not None
        
    except Exception as e:
        print("Error al verificar incidencia:", e)
        return False
        
    finally:
        cursor.close()
        connection.close()
     
##BUSCAR TIKET POR INCIDENCIA
def buscar_tiket( id_categoria_incidencia=None,
                  id_Empleado_solicitante= None,
                 nombre= None,
                 descripcion=None,
                 nombre_incidencia = None, 
                 prioridad=None, 
                 asignado=None,
                 estado=None):
    connector=get_connector()
    
    if connector is None:
        return False, "Error al conectar con base de datos"
    
    try:
        cursor= connector.cursor()
        sql="""
         SELECT 
            t.id_Tiket,
            c.id_categoria_incidencia,
            e.id_Empleado_solicitante,
            e.nombre,
            t.descripcion,
            c.nombre_incidencia,
            t.prioridad,
            t.asignado,
            c.estado
            
        FROM tiket t
        JOIN empleado_solicitante e 
            ON t.Empleado_solicitante_id_Empleado_solicitante = e.id_Empleado_solicitante
        JOIN categorias_incidencia c 
            ON t.Categorias_incidencia_id_categoria_incidencia = c.id_categoria_incidencia
        WHERE 1=1
        """
        
        valores=[]
        
        if id_categoria_incidencia:
            sql += " and c.id_categoria_incidencia=%s"
            valores.append(id_categoria_incidencia)
            
        if id_Empleado_solicitante:
            sql += " and e.id_Empleado_solicitante=%s"
            valores.append(id_Empleado_solicitante)
        
        if nombre:
            sql += " and e.nombre like %s"
            valores.append(f"%{nombre}%")
            
        if descripcion:
            sql += " and t.descripcion like %s"
            valores.append(f"%{descripcion}%")
            
        if nombre_incidencia:
            sql += " and c.nombre_incidencia like %s"
            valores.append(f"%{nombre_incidencia}%")
            
        if prioridad:
            sql += " and t.prioridad like %s"
            valores.append(f"%{prioridad}%")
            
        if asignado:
            sql += " and t.asignado like %s"
            valores.append(f"%{asignado}%")
        
        if estado:
            sql += " and c.estado like %s"
            valores.append(f"%{estado}%")
            
        cursor.execute(sql,tuple(valores))
        datos = cursor.fetchall()
        return datos
    except Exception as e:
        print(f"Error al buscar ticket: {e}")
        return []
    finally:
        cursor.close()
        connector.close()
        
## ACTUALIZAR TIKET
def actualiza_tiket(id_Tiket,
                    descripcion,
                    prioridad,
                    asignado, 
                    estado):
    connector= get_connector()
    
    if connector is None:
        return False, "Error al conectar con base de datso"
    
    try:
        cursor= connector.cursor()
        sql="""
        UPDATE tiket t
        JOIN categorias_incidencia c
        ON t.Categorias_incidencia_id_categoria_incidencia = c.id_categoria_incidencia
        SET
        """
        valores=[]
        
    
        if descripcion is not None:
            sql += " t.descripcion=%s,"
            valores.append(descripcion)
            
        if prioridad is not None:
            sql += " t.prioridad=%s,"
            valores.append(prioridad,)
            
        if asignado is not None:
            sql += " t.asignado=%s,"
            valores.append(asignado)
            
        if estado is not None:
            sql += " c.estado=%s,"
            valores.append(estado)
            
        sql = sql.rstrip(", ")
        
        if not valores:
            return False, " no hay valores para actualizar"
        
        if not id_Tiket:
            return False, "Se debe proporcionar el valor del ID"
            
        if id_Tiket :
             sql += " where t.id_Tiket=%s"
             valores.append(id_Tiket)
        
        
        cursor.execute(sql,tuple(valores))
        connector.commit()
        return True,"Ticket actualizado correctamente"
        
    except Exception as e:
        return False, f"Error al actualizar ticket:{e}"
    finally:
        cursor.close()
        connector.close()

## ELIMINAR TIKET ##
def eliminar_tiket(id_Tiket):
    connectro=get_connector()
    
    if connectro is None:
        return False, "Error al conectar con base de datos"
    
    if not id_Tiket:
        return False, "Se debe proporcionar el ID del ticket"
    
    try:
        cursor=connectro.cursor()
        sql="""
        delete from tiket
        where id_Tiket=%s
        """
        cursor.execute(sql,(id_Tiket,))
        connectro.commit()
        return True, "Se elimina Ticket correctamente"
    except Exception as e:
        return False, " No se pudo eliminar Tiket"
    finally:
        cursor.close()
        connectro.close()

## TABLA TIKET ##        
def tabla_tikets():
    connection = get_connector()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        sql = """
        SELECT  
            t.id_Tiket,
            i.id_categoria_incidencia,
            e.id_Empleado_solicitante,
            e.nombre,
            t.descripcion,
            i.nombre_incidencia,
            t.prioridad,
            t.asignado,
            i.estado
            FROM tiket t
            LEFT JOIN categorias_incidencia i
            ON  t.Categorias_incidencia_id_categoria_incidencia=i.id_categoria_incidencia
            LEFT JOIN empleado_solicitante e 
            ON  t.Empleado_solicitante_id_Empleado_solicitante= e.id_Empleado_solicitante
             
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return datos
    except Exception as e:
        print("Error al obtener categorías:", e)
        return []
    finally:
        cursor.close()
        connection.close()  
def obtener_tiket_id(id_Tiket):
    connection = get_connector()
    
    if connection is None:
        return None
    
    try:
        cursor= connection.cursor()
        sql="""
        SELECT  
            t.id_Tiket,
            i.nombre_incidencia,
            e.id_Empleado_solicitante,
            e.nombre,
            t.descripcion,
            t.prioridad,
            t.asignado,
            t.estado
            FROM tiket t
            LEFT JOIN categorias_incidencia i
            ON  t.Categorias_incidencia_id_categoria_incidencia=i.id_categoria_incidencia
            LEFT JOIN empleado_solicitante e 
            ON  t.Empleado_solicitante_id_Empleado_solicitante= e.id_Empleado_solicitante
             
        """
        cursor.execute(sql,(id_Tiket))
        dato = cursor.fetchone()
        return dato
    except Exception as e:
        print(f"Error al obtener ticket por el ID: {e} ")
        return None
    finally:
        cursor.close()
        connection.close()