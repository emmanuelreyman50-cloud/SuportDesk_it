import mysql.connector
from mysql.connector import Error

def get_connector():
    
    try:
        connection= mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sena2025*",
            database="supportdeck_it" 
        )
        
        return connection
    except Error as e:
        print(f"error al conectar a MySQL: {e}")
        return None