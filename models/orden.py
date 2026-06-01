from database import conectar
from datetime import datetime

def crear_tabla_orden():
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS ordenes(
                           id                       INT AUTO_INCREMENT PRIMARY KEY,
                           id_cliente               INT NOT NULL,
                           fecha                    DATETIME NOT NULL,
                           total                    DECIMAL(10,2) DEFAULT 0,
                           FOREIGN KEY (id_cliente)  REFERENCES clientes(id)
                       )
                       """)
        
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS orden_productos(
                           id                           INT AUTO_INCREMENT PRIMARY KEY,
                           id_orden                     INT NOT NULL,
                           id_producto                  INT NOT NULL,
                           cantidad                     INT NOT NULL,
                           precio_unitario              DECIMAL(10,2) NOT NULL,
                           FOREIGN KEY (id_orden)       REFERENCES ordenes(id),
                           FOREIGN KEY (id_producto)    REFERENCES productos(id)        
                       )
                       """)
        
        conexion.commit()
        print("tablas de orden listas")
        
        cursor.close()
        conexion.close()
        


#_______________CREAR_____________
def crear_orden(id_cliente, items):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        try:
            conexion.start_transaction()
            
            cursor.execute("""
                           INSERT INTO ordenes(id_cliente,fecha,total)
                           VALUES (%s,%s,0)
                           """, (id_cliente,datetime.now()))
            
            id_orden = cursor.lastrowid
            total = 0
            
            for item in items:
                id_producto = item["id_producto"]
                cantidad = item["cantidad"]
                
                cursor.execute(
                    "SELECT nombre,precio,stock FROM productos WHERE id = %s"
                    ,(id_producto,)
                )
                
                producto = cursor.fetchone()
                
                if not producto:
                    raise Exception(f"Producto {id_producto} no reigstrado")
                
                nombre,precio,stock = producto
                
                if stock < cantidad:
                    raise Exception(f"Stock insuficiente para '{nombre}' (stock: {stock})")
                
                cursor.execute("""
                               INSERT INTO orden_productos(id_orden, id_producto, cantidad, precio_unitario)
                               VALUES (%s, %s, %s, %s)
                                """, (id_orden, id_producto, cantidad, precio))
                
                cursor.execute("""
                               UPDATE productos SET stock = stock - %s WHERE id = %s
                               """, (cantidad, id_producto))
                
                total += precio * cantidad
                
            cursor.execute(
                "UPDATE ordenes SET total = %s WHERE id = %s",
                (total, id_orden)
            )
                
            conexion.commit()
            print(f"Orden #{id_orden} creada - Total: ${total:.2f}")
            return id_orden
        except Exception as e:
            conexion.rollback()
            print(f"Error al crear la orden: {e}")
            return None
        
        finally:
            cursor.close()
            conexion.close()

#_____________:VER ORDEN__________
def ver_orden(id_orden):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        #join trae los datos de las tablas
        cursor.execute("""
                       SELECT o.id, c.nombre, o.fecha, o.total
                       FROM ordenes o JOIN clientes c ON o.id_cliente = c.id
                       WHERE o.id = %s
                       """, (id_orden,))
        
        orden = cursor.fetchone()
        
        if not orden:
            print(f"No existe la orden {id_orden}")
            return
        
        print(f"\n══ Orden #{orden[0]} ══")
        print(f"Cliente : {orden[1]}")
        print(f"Fecha   : {orden[2]}")
        print(f"\n{'Producto':<25} {'Cantidad':<10} {'Precio unit.':<15} {'Subtotal'}")
        print("-" * 60)
        
        cursor.execute("""
                       SELECT p.nombre, op.cantidad, op.precio_unitario,
                       (op.cantidad * op.precio_unitario) AS subtotal
                       FROM orden_productos op
                       JOIN productos p ON op.id_producto = p.id
                       WHERE op.id_orden = %s           
                       """, (id_orden,))
        
        for item in cursor.fetchall():
            print(f"{item[0]:<25} {item[1]:<10} ${item[2]:<14} ${item[3]:.2f}")
            
        print("-" * 60)
        print(f"{'TOTAL':<50} ${orden[3]:.2f}")
        
        cursor.close()
        conexion.close()
        


#__________Listar ordenes_____________
def listar_ordenes():
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()     
        
        cursor.execute("""
                       SELECT o.id, c.nombre, o.fecha, o.total
                       FROM ordenes o 
                       JOIN clientes c ON o.id_cliente = c.id
                       ORDER BY o.fecha DESC
                       """)
        
        ordenes = cursor.fetchall()
        
        if not ordenes:
            print("No hay ordenes registradas")
        else:
            print(f"\n{'ID':<5} {'Cliente':<25} {'Fecha':<25} {'Total'}")
            print("-" * 65)
            for o in ordenes:
                print(f"{o[0]:<5} {o[1]:<25} {str(o[2]):<25} ${o[3]:.2f}")

        cursor.close()
        conexion.close()
        
    