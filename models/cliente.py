from database import conectar

def crear_tabla_clientes():
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS clientes(
                           id               INT AUTO_INCREMENT PRIMARY KEY,
                           nombre           VARCHAR(100) NOT NULL,
                           email            VARCHAR(100) NOT NULL UNIQUE,
                           telefono         VARCHAR(20),
                           direccion        VARCHAR(200)
                       )
                       """)
        conexion.commit()
        print("Tabla 'clientes' lista")
        cursor.close()
        conexion.close()
        
#___________________CRUD___________________
#____CREATE____

def crear_cliente(nombre,email,telefono,direccion):
    conexion = conectar()
    if conectar:
        cursor = conexion.cursor()
        
        try: 
            sql = """
                INSERT INTO clientes(nombre,email,telefono,direccion)
                VALUES(%s,%s,%s,%s)
            """
        
            cursor.execute(sql,(nombre,email,telefono,direccion))
            conexion.commit()
            print(f"Cliente {nombre} registrado con exito!")
        except Exception as e:
            print(f"Error: ese mail ya esta registrado ({e})")
            
        cursor.close()
        conexion.close()
        
#_______READ_______
def listar_clientes():
    conexion = conectar()
    if conectar:
        cursor = conexion.cursor()
        
        cursor.execute("SELECT * FROM clientes")
        clientes = cursor.fetchall()
        
        if not clientes:
            print("No hay clientes registrados aun")
        else:
            print(f"\n{'ID':<5} {'Nombre':<25} {'Email':<30} {'Teléfono':<15} {'Dirección'}")
            print("-" * 85)
            for c in clientes:
                print(f"{c[0]:<5} {c[1]:<25} {c[2]:<30} {c[3]:<15} {c[4]}")
                
        cursor.close()
        conexion.close()
    
#_______UPDATE______
def actualizar_cliente(id, nombreNuevo,telefonoNuevo,direccionNueva):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        sql = """
                UPDATE clientes
                SET nombre = %s, telefono = %s, direccion =%s
                WHERE id = %s
            """
        cursor.execute(sql, (nombreNuevo,telefonoNuevo,direccionNueva,id))
        conexion.commit()
        
        if cursor.rowcount > 0:
            print(f"Cliente {id} actualizado con exito")
        else:
            print(f"No se encontro un cliente con el ID {id}")
        
        cursor.close()
        conexion.close()
        
#_______DELETE______
def eliminar_cliente(id):
    conexion = conectar()
    if conectar:
        cursor = conexion.cursor()
        
        sql = """
                DELETE FROM clientes
                WHERE id = %s
            """
        cursor.execute(sql,(id,))
        conexion.commit()
        
        if cursor.rowcount > 0:
            print(f"Cliente {id} eliminado con exito")
        else:
            print(f"No se encontro un cliente con el ID {id}")
    
        cursor.close()
        conexion.close()
        
        
#_____BUSCAR____
def buscar_cliente(dato):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        sql = """
                SELECT * FROM clientes 
                WHERE nombre LIKE %s OR email LIKE %s OR id LIKE %s
            """
        comodin = f"%{dato}%"
        cursor.execute(sql,(comodin,comodin,comodin))
        cliente = cursor.fetchall()
        
        if not cliente:
            print(f"No se encontraron clientes con '{dato}'")
        else:
            print(f"\n{'ID':<5} {'Nombre':<25} {'Email':<30} {'Teléfono':<15} {'Dirección'}")
            print("-" * 85)
            for c in cliente:
                print(f"{c[0]:<5} {c[1]:<25} {c[2]:<30} {c[3]:<15} {c[4]}")
        
        cursor.close()
        conexion.close()