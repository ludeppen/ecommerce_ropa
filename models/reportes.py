from database import conectar

def productos_bajo_stock(limite = 5):
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        
        cursor.execute("""
                       SELECT * FROM productos
                       WHERE stock <= %s
                       ORDER BY stock ASC
                       """,(limite,))
        
        productos = cursor.fetchall()
        
        if not productos:
            print(f"No hay productos con stock menor a {limite}")
        else:
            print(f"\n  Productos con stock bajo (≤ {limite}):")
            print(f"\n{'Nombre':<25} {'Categoría':<15} {'Talle':<8} {'Stock'}")
            print("-" * 55)
            for p in productos:
                print(f"{p[0]:<25} {p[1]:<15} {p[2]:<8} {p[3]}")
                
        cursor.close()
        conexion.close()
        
    #_______________VENTAS POR FECHA____________
    def ventas_por_fechas(desde,hasta):
        conexion = conectar()
        if conexion:
            cursor = conexion.cursor()
            
            cursor.execute("""
                           SELECT DATE(o.fecha) AS dia,
                           COUNT(o.id) AS cantidad_ordenes,
                           SUM(o.total) AS total_vendido
                           FROM ordenes o 
                           WHERE DATE(o.fecha) BETWEEN %s AND %s
                           ORDER BY dia ASC
                           """, (desde,hasta))
            
            resultados = cursor.fetchall()
            
            if not resultados:
                print(f"No hay ventas en ese periodo")
            else:
                total_general = 0
                print(f"\n{'Fecha':<15} {'Órdenes':<10} {'Total vendido'}")
                print("-" * 40)
                for r in resultados:
                    print(f"{str(r[0]):<15} {r[1]:<10} ${r[2]:.2f}")
                    total_general += r[2]
                print("-" * 40)
                print(f"{'TOTAL GENERAL':<25} ${total_general:.2f}")
            
            cursor.close()
            conexion.close()
            
#_____________PRODUCTOS MAS VENDIDOS_______________ 
def productos_mas_vendidos(top = 5):
    conexion = conectar()
            
        