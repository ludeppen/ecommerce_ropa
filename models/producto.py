from database import conectar

def crear_tabla_producto():
    conexion = conectar()
    if conexion:
       cursor = conexion.cursor()
       cursor.execute("""
                      CREATE TABLE IF NOT EXISTS productos (
                         id         INT AUTO_INCREMENT PRIMARY KEY,
                         nombre     VARCHAR(100) NOT NULL,
                         categoria  VARCHAR(100),
                         talle      VARCHAR(10),
                         precio     DECIMAL(10, 2) NOT NULL,
                         stock      INT DEFAULT 0 NOT NULL
                        )
         """) 
       conexion.commit()
       print("Tabla creada con exito")
       cursor.close()
       conexion.close()
       
    #__________________CRUD_____________________
    
#____CREATE____
def agregar_producto(nombre, categoria, talle, precio, stock):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
            
        sql = """
        INSERT INTO productos(nombre, categoria, talle, precio, stock)
        VALUES(%s, %s, %s, %s, %s)
        """
        valores = (nombre, categoria, talle, precio, stock)
            
        cursor.execute(sql,valores)
        conexion.commit()
        print("Producto agregado con exito!")
        cursor.close()
        conexion.close()
            
#____READ____
def obtener_productos():
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos")
        
        productos = cursor.fetchall()
        
        if not productos:
            print("No hay productos registrados aun!")
        else:
            print(f"\n{'ID':<5} {'Nombre':<20} {'Categoria':<25} {'Talle':<5} {'Precio':<10} {'Stock'}")
            print("-" * 75)
            for p in productos:
                print(f"{p[0]:<5} {p[1]:<20} {p[2]:<15} {p[3]:<8} ${p[4]:<9} {p[5]}")
        
        cursor.close()
        conexion.close()


#____UPDATE____
def actualizar_producto(id_producto, nombre_nuevo,categoria_nueva, talle_nuevo, precio_nuevo, stock_nuevo):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        sql = """
        UPDATE productos 
        SET nombre = %s, categoria =%s, talle =%s, precio=%s, stock =%s
        WHERE id = %s
        """
        
        valores = (nombre_nuevo,categoria_nueva, talle_nuevo, precio_nuevo, stock_nuevo,id_producto)
        
        cursor.execute(sql,valores)
        conexion.commit()
        
        if(cursor.rowcount > 0):
            print("Producto {'id_producto'} actualizado con exito")
        else:
            print("No se encontro el producto con el ID {id_producto}")
            
        cursor.close()
        conexion.close()
        
        
#____DELETE____
def eliminar_producto(id_producto):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        sql = """
        DELETE FROM productos WHERE id = %s
        """
        
        cursor.execute(sql,(id_producto,))
        conexion.commit()
        
        if cursor.rowcount > 0:
            print(f"Producto {id_producto} eliminado con exito")
        else:
            print(f"No se encontro el producto con el ID {id_producto}")
            
        cursor.close()
        conexion.close()