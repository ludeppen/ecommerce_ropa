from models.producto import crear_tabla_producto, agregar_producto, obtener_productos,actualizar_producto,eliminar_producto
from models.cliente import crear_tabla_clientes,crear_cliente,listar_clientes,actualizar_cliente,eliminar_cliente,buscar_cliente
from models.orden import crear_tabla_orden,crear_orden,listar_ordenes,ver_orden
def menuPrincipal():
    while True:
        print("\n── Tienda de Ropa ──")
        print("1. Administrar Clientes")
        print("2. Administrar Productos")
        print("3. Administrar ordenes")
        print("0. Salir")
        
        opcion = int(input("\nIngrese una opcion: "))
        
        match opcion:
            case 1: 
                menuCliente()
            case 2:
                menuProducto()
            case 3:
                menuOrdenes()
            case 0:
                print("Hasta luego...")
                break
            case _:
                print("Opcion no valida")

def menuCliente():
    while True:
        print("\n── Gestión de Clientes ──")
        print("1. Agregar cliente")
        print("2. Listar cliente")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("5. Buscar cliente")
        print("0. Salir")
        
        opcion = int(input("\nIngrese una opcion: "))
        
        match opcion:
            case 1: 
                agregarCliente()
            case 2:
                listarClientes()
            case 3:
                actualizarCliente()
            case 4:
                eliminarCliente()
            case 5:
                buscarCLiente()
            case 0:
                break
            case _:
                print("Opcion no valida")
                
def menuProducto():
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
                break
            case _:
                print("Opcion no valida")

def menuOrdenes():
    while True:
        print("\n── Ordenes de Compras ──")
        print("1. Nueva Orden")
        print("2. Buscar Orden")
        print("3. Listar Ordenes")
        print("0. Salir")
        
        opcion = int(input("\nIngrese una opcion: "))
        
        match opcion:
            case 1: 
                crearOrden()
            case 2:
                buscarOrden()
            case 3:
                listarOrdenes()
            case 0:
                break
            case _:
                print("Opcion no valida")
#____________________________________________________________________________
#____________________________________CLIENTES________________________________
#____________________________________________________________________________

def agregarCliente():
    nombre = input("Nombre: ")
    email = input("Email: ")
    telefono = input("Telefono: ")
    direccion = input("Direccion: ")
    
    crear_cliente(nombre,email,telefono,direccion)


def listarClientes():
    listar_clientes()


def actualizarCliente():
    listarClientes()
    id = int(input("Ingrese el ID: "))
    nombre = input("Nombre nuevo: ")
    telefono = input("Telefono nuevo: ")
    direccion = input("Direccion nuevo: ")
    
    actualizar_cliente(id,nombre,telefono,direccion)

def eliminarCliente():
    listarClientes()
    id = int(input("Ingrese el ID:"))
    confirmar = input(f"¿Esta seguro que desea eliminar el cliente {id}? s/n: ")
    if confirmar.lower() == "s":
        eliminar_cliente(id)
        
def buscarCLiente():
    dato = input("Buscar por nombre,email o nombre: ") 
    buscar_cliente(dato)
#____________________________________________________________________________
#___________________________________PRODUCTOS________________________________
#____________________________________________________________________________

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
        
        
        
#____________________________________________________________________________
#___________________________________ORDENES__________________________________
#____________________________________________________________________________


def crearOrden():
    listar_clientes()
    id_cliente = int(input("\nID del cliente: "))
    
    items = []
    while True:
        listarProductos()
        id_producto = input("\nID del producto (0 para salir): ")
        if id_producto == "0":
            break
        cantidad = int(input("Cantidad: "))
        items.append({
            "id_producto": int(id_producto),
            "cantidad": cantidad
        })
        
        if items:
            crear_orden(id_cliente,items)
        else:
            print("No agregaste ningun producto")
            

def buscarOrden():
    id = int(input("\n ID de la orden: "))
    ver_orden(id)
    
def listarOrdenes():
    listar_ordenes()