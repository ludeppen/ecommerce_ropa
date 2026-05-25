import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="eccomerce_ropa"
        )
        if conexion.is_connected():
            return conexion;
    except Error as e:
        print("Error al conectar la base de datos: {e}")
        return None
    
