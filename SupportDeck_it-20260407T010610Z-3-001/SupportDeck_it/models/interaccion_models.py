from Config.SupportDeck_it import get_connector

### AUTO-COMPLETAR ##
def auto_completar_interacciones(id_Tiket):
    connector = get_connector()
    
    if not connector:
        return False, "Error de conexion con la base de datos", None
    
    try:
        cursor = connector.cursor()
        sql = """
        SELECT t.id_Tiket,
               tt.id_Tecnico,
               tt.nombre
        FROM tiket t
        JOIN tecnico_has_tiket h
        ON t.id_Tiket = h.Tiket_id_Tiket
        JOIN tecnico tt 
        ON h.Tecnico_id_Tecnico = tt.id_Tecnico
        WHERE t.id_Tiket = %s
        """
        cursor.execute(sql,(id_Tiket,))
        resultado = cursor.fetchone()
        
        if resultado:
            return True, "Ticket y tecnico encontrados", resultado
        else:
            return False, "No se encontro ticket ni tecnico",None
    except Exception as e:
        return False, f"No se encontro ticket no tecnico: {e}",None
    finally:
        connector.close()
        
## AGREGAR ##
def agregar_interacciones(id_Tiket, descripcion, fecha, id_Tecnico):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar la base de datos."
    
    try:
        cursor = connector.cursor()
        sql = """
        INSERT INTO interacciones (id_Tiket, descripcion, fecha, id_Tecnico)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql,(id_Tiket, descripcion, fecha, id_Tecnico))
        connector.commit()
        return True, "interaccion agregada."
    
    except Exception as e:
        return False, f"La interaccion no se ha podido agregar: {e}"
    finally:
        cursor.close()
        connector.close()
        
## BUSCAR ##
def buscar_interaccion(id_interacciones = None,
                      id_Tiket = None,
                      id_Tecnico = None,
                      nombre = None,
                      descripcion = None,
                      fecha = None):
    connector = get_connector()
    
    if connector is None:
        return False, "Error al conectar la base da datos."
    
    try:
        cursor = connector.cursor()
        sql = """
        SELECT i.id_interacciones,
               t.id_Tiket,
               tt.id_Tecnico,
               tt.nombre,
               i.descripcion,
               i.fecha
        FROM tiket t
        INNER JOIN tecnico_has_tiket h
        ON t.id_Tiket = h.Tiket_id_Tiket
        INNER JOIN tecnico tt 
        ON h.Tecnico_id_Tecnico = tt.id_Tecnico
        INNER JOIN interacciones i
        ON tt.id_Tecnico = i.id_Tecnico
        WHERE 1=1
        """
        valores = []
        
        if id_interacciones:
            sql+=" and i.id_interacciones like %s"
            valores.append(f"%{id_interacciones}%")
        
        if id_Tiket:
            sql+=" and t.id_Tiket like %s"
            valores.append(f"%{id_Tiket}%")
            
        if id_Tecnico:
            sql+=" and tt.id_Tecnico like %s"
            valores.append(f"%{id_Tecnico}%")
            
        if nombre:
            sql+=" and tt.nombre like %s"
            valores.append(f"%{nombre}%")
        
            
        if descripcion:
            sql+=" and i.descripcion like %s"
            valores.append(f"%{descripcion}%")
            
        if fecha:
            sql+=" and i.fecha like %s" 
            valores.append(f"%{fecha}%")
        
        cursor.execute(sql,tuple(valores))
        datos= cursor.fetchall()
        return datos
    
    except Exception as e:
        print(f"Error al buscar la interaccion:{e}")
        return[]
    
    finally:
        cursor.close()
        connector.close()
        
## TABLA ##
def tabla_interaciones():
    connection = get_connector()
    
    if connection is None:
        return[]
    
    try:
        cursor = connection.cursor()
        sql= """
        SELECT i.id_interacciones,
               t.id_Tiket,
               tt.id_Tecnico,
               tt.nombre,
               i.descripcion,
               i.fecha
        FROM tiket t
        INNER JOIN tecnico_has_tiket h
        ON t.id_Tiket = h.Tiket_id_Tiket
        INNER JOIN tecnico tt 
        ON h.Tecnico_id_Tecnico = tt.id_Tecnico
        INNER JOIN interacciones i
        ON tt.id_Tecnico = i.id_Tecnico
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        return datos
    except Exception as e:
        print("Error al ontener interaccion", e)
        return[]
    finally:
        cursor.close()
        connection.close()
        
        
def verificar_interacciones(id_Tiket):
    connector = get_connector()
    
    if connector is None:
        return False
    
    try:
        id_Tiket = int(str(id_Tiket).strip())
        cursor = connector.cursor(buffered=True)
        sql ="""
        SELECT id_Tiket FROM tiket WHERE id_Tiket = %s
        """
        cursor.execute(sql,(id_Tiket,))
        resultado = cursor.fetchone()
        
        return resultado is not None
    
    except Exception as e:
        print("Error al verificar tiket:", e)
        return False
    finally:
        cursor.close()
        connector.close()        