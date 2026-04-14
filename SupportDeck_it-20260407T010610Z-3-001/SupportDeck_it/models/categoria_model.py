from Config.SupportDeck_it import get_connector


## AUTO-COMPLETACO ##
def buscar_empleado(id_Empleado_solicitante):
    conexion = get_connector()
    
    if not conexion:
        return False, "Error de conexion", None
    
    try:
        cursor = conexion.cursor()
        sql= """
        SELECT  id_Empleado_solicitante,
                nombre
        FROM empleado_solicitante
        WHERE id_Empleado_solicitante = %s
        """
        cursor.execute(sql,(id_Empleado_solicitante,))
        resultado = cursor.fetchone()
        if resultado :
            return True, "Incidencia encontrada.", resultado
        else:
            return False, "No se encontro la incidencia.", None
    except Exception as e:
        return False, f"Error al buscar incidencia: {e}", None
    finally:
        conexion.close()
        
## TABLA ##
def tabla_incidencia():
    connection = get_connector()
    
    if connection is None:
        return[]
    
    try:
        cursor = connection.cursor()
        sql = """
        SELECT DISTINCT c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.Descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return datos
    except Exception as e:
        print("Error al obtener incidenia:", e)
        return []
    finally:
        cursor.close()
        connection.close()
        

## OPERACIONES CRUD ##
# AGREGAR INCIDENCIA #
def agregar_incidencia(Empleado_solicitante_id_Empleado_solicitante,
                       equipo,
                       descripcion, 
                       nombre_incidencia,
                       estado):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar con la base de datos."
    
    try:
        cursor = connector.cursor()
        sql="""
        insert into categorias_incidencia ( Empleado_solicitante_id_Empleado_solicitante, equipo, descripcion, nombre_incidencia, estado)
        values(%s,%s,%s,%s,%s)"""
        cursor.execute(sql,(Empleado_solicitante_id_Empleado_solicitante, equipo,descripcion, nombre_incidencia,  estado))
        connector.commit()
        return True, "Incidencia agregada correctamente."
        
    except Exception as e:
        return False, " la incidencia no se ha podido agregar."
    finally:
        cursor.close()
        connector.close()
def verificar_id_empleado(id_Empleado_solicitante): 
    connector = get_connector()
    
    if connector is None:
        return False
    
    try:
        cursor = connector.cursor(buffered=True)
        sql= """SELECT id_Empleado_solicitante FROM empleado_solicitante WHERE id_Empleado_solicitante = %s"""
        cursor.execute(sql,(id_Empleado_solicitante,))
        resultado = cursor.fetchone()
        
        return resultado is not None
    
    except Exception as e:
        print("Error al verificar incidencia:", e)
        return False
    finally:
        cursor.close()
        connector.close() 
      
## BUSCAR INCIDENCIA ##  
def buscar_incidencia( id_Empleado_solicitante = None,
                      nombre = None,
                      equipo = None,  
                      descripcion = None,
                      nombre_incidencia = None,
                      estado = None):
    connector= get_connector()
        
    if connector is None:
            return False, "error al conectar base de datos."
        
    try:
        cursor= connector.cursor()
        sql="""
        SELECT e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        where 1=1
            """
        valores =[]
        
        if id_Empleado_solicitante:
            sql+=" and id_Empleado_solicitante like %s"
            valores.append(f"%{id_Empleado_solicitante}%")
            
        if nombre:
            sql+=" and nombre like %s"
            valores.append(f"%{nombre}%")
        
        if equipo:
            sql+=" and equipo like %s"
            valores.append(f"%{equipo}%")
            
        if nombre_incidencia:
            sql+=" and nombre_incidencia like %s"
            valores.append(f"%{nombre_incidencia}%")
            
        if descripcion:
            sql+=" and descripcion like %s"
            valores.append(f"%{descripcion}%")
            
        if estado:
            sql+=" and estado like %s" 
            valores.append(f"%{estado}%")           
        
        cursor.execute(sql,tuple(valores))
        datos= cursor.fetchall()
        return datos
    
    except Exception as e:
        print(f"Error al buscar la incidencia:{e}")
        return[]
    
    finally:
        cursor.close()
        connector.close()
        
## ACTUALIZAR INCIDENCIA ##
def actualizar_incidencia( id_categoria_incidencia,
                          equipo,
                          descripcion, 
                          nombre_incidencia,
                          estado):
    connector=get_connector()
    
    if connector is None:
        return False, "Error al conectar con la base de datos"
    
    try:
        cursor= connector.cursor()
        sql="""
        UPDATE categorias_incidencia SET
        """
        valores =[]
        
        
        if equipo is not None:
            sql += " equipo=%s,"
            valores.append(equipo)
            
        if descripcion is not None:
            sql += " descripcion=%s,"
            valores.append(descripcion)
            
        if nombre_incidencia is not None:
            sql += " nombre_incidencia=%s,"
            valores.append(nombre_incidencia)
       
        if estado is not None:
            sql += " estado=%s,"
            valores.append(estado)
        
        sql = sql.rstrip(", ") 
         
        if not id_categoria_incidencia:
            return False, "Se debe proporcionar el valor del ID"
        
        if not valores:
            return False, " no hay valores para actualizar"
        
        if id_categoria_incidencia:
            sql += " where id_categoria_incidencia=%s"
            valores.append(id_categoria_incidencia)
        
        cursor.execute(sql,tuple(valores))
        connector.commit()
        return True, "incidencia actualizada correctamente"
    except Exception as e:
        return False, f"Error al actualizar la incidencia: {e}"
    finally:
        cursor.close()
        connector.close()
        
## ELIMINAR INCIDENCIA ##
def eliminar_incidencia(id_categoria_incidencia):
    connector= get_connector()
    
    if connector is None:
        return False,"Error al conectar con la base de datos."
    
    if not id_categoria_incidencia:
            return False, "Se debe colocar el valor del ID"
    
    try:
        cursor= connector.cursor()
        sql="""
        delete from categorias_incidencia
        where id_categoria_incidencia=%s
        """
       
        cursor.execute(sql,(id_categoria_incidencia,))
        connector.commit()
        return True, "Incidencia eliminada correctamente"
    
    except Exception as e:
        return False, f"Error al eliminar incidenica: {e}"
    finally:
        cursor.close()
        connector.close()
        
#### TIPOS DE INCIDENICA ####
## TODOS ##
def incidencia_todos():
    connector = get_connector()
    
    if connector is None:
        return False, "No se pudo conectar con la base de datos", None
    
    try:
        cursor= connector.cursor()
        sql="""
        SELECT c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
    
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return True, "Tipo de incidenia: todos", datos
    except Exception as e:
        return False, f"No se pudo buscar las incideicas por: {e}", None
    finally:
        cursor.close()
        connector.close()
## HARDWARE ##
def incidencia_hardware():
    connector = get_connector()
    
    if connector is None:
        return False, "No se pudo conectar con la base de datos", None
    
    try:
        cursor= connector.cursor()
        sql="""
        SELECT c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        where lower(nombre_incidencia)  like  'hardware%'
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return True, "Tipo de incidenia: Hardware",datos
    except Exception as e:
        return False, f"No se pudo buscar las incidencia por: {e}",None
    finally:
        cursor.close()
        connector.close()
## SOFTWARE ##
def incidencia_software():
    connector = get_connector()
    
    if connector is None:
        return False, "No se pudo conectar con la base de datos",None
    
    try:
        cursor= connector.cursor()
        sql="""
        select c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        where lower(nombre_incidencia)  like  'software%'
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return True, "Tipo de incidenia: Software",datos
    except Exception as e:
        return False, f"No se pudo buscar las incideicas por: {e}",None
    finally:
        cursor.close()
        connector.close()
## ACCESOS ##
def incidencia_accesos():
    connector = get_connector()
    
    if connector is None:
        return False, "No se pudo conectar con la base de datos", None
    
    try:
        cursor= connector.cursor()
        sql="""
        select c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        where lower(nombre_incidencia)  like  'accesos%'
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return True, "Tipo de incidenia: accesos", datos
    except Exception as e:
        return False, f"No se pudo buscar las incideicas por: {e}",None
    finally:
        cursor.close()
        connector.close()
        
def incidencia_red():
    connector = get_connector()
    
    if connector is None:
        return False, "No se pudo conectar con la base de datos", None
    
    try:
        cursor= connector.cursor()
        sql="""
        select c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        where lower(nombre_incidencia)  like  'red%'
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return True, "Tipo de incidenia: Red",datos
    except Exception as e:
        return False, f"No se pudo buscar las incideicas por: {e}",None
    finally:
        cursor.close()
        connector.close()
          
def incidencias_otros():
    connector= get_connector()
    
    if connector is None:
        return False, "No se pudo conectar a la base de datos",None
    
    try:
        cursor=connector.cursor()
        sql="""
        select c.id_categoria_incidencia,
               e.id_Empleado_solicitante,
               e.nombre,
               c.equipo,
               c.descripcion,
               c.nombre_incidencia,
               c.estado
        FROM empleado_solicitante e 
        INNER JOIN categorias_incidencia c
        ON e.id_Empleado_solicitante = c.Empleado_solicitante_id_Empleado_solicitante
        WHERE LOWER(nombre_incidencia) not like 'hardware%'
        AND LOWER(nombre_incidencia) not like 'software%'
        AND LOWER(nombre_incidencia) not like 'accesos%'
        AND LOWER(nombre_incidencia) not like 'red%'
        """
        cursor.execute(sql)
        datos=cursor.fetchall()
        
        return True, "Otras incidencias",datos
    except Exception as e:
        return False, f"No se puedo buscar otras incidencias: {e}",None
    finally:
        cursor.close()
        connector.close()
        
    
            
        