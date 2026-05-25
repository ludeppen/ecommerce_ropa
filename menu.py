from models.producto import crear_tabla_producto, agregar_producto, obtener_productos,actualizar_producto,eliminar_producto

def menu():
    while True:
        print("\n── Gestión de Productos ──")
        print("1. Agregar producto")
        print("2. Listar productos")
        print("3. Actualizar productos")
        print("4. Eliminar producto")
        print("0. Salir")
        
        opcion = int(input("\nIngrese una opcion: "))
        
        match opcion:
            case 1: 
                agregarProducto()
            case 2:
                listarProductos()
            case 3:
                actualizarProductos()
            case 4:
                eliminarProducto()
            case 0:
                print("Hasta luego...")
                break
            case _:
                print("Opcion no valida")
                
def agregarProducto():
    nombre = input("Nombre: ")
    categoria = input("Categoria (remera/pantalon/buzo/etc): ")
    talle = input("Talle (S/M/L/XL/etc):")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    
    agregar_producto(nombre,categoria,talle,precio,stock)

def listarProductos():
    obtener_productos()


def actualizarProductos():
    listarProductos()
    id = int(input("Ingrese el ID: "))
    nombre = input("Nombre nuevo: ")
    categoria = input("Categoria nueva: ")
    talle = input("Talle nuevo:")
    precio = float(input("Precio nuevo: "))
    stock = int(input("Stock nuevo: "))
    
    actualizar_producto(id,nombre,categoria,talle,precio,stock)
    
def eliminarProducto():
    listarProductos()
    id = int(input("Ingrese el ID:"))
    confirmar = input(f"¿Esta seguro que desea eliminar el producto {id}? s/n: ")
    if confirmar.lower() == "s":
        eliminar_producto(id)