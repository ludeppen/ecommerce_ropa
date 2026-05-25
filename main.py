from models.producto import crear_tabla_producto, agregar_producto, obtener_productos,actualizar_producto,eliminar_producto
from menu import menu

def main():
    print("\n____ E-commerce de Ropa ___")
    print("Iniciando base de datos...")
    crear_tabla_producto()
    menu()
    
    
if __name__ == "__main__":
    main()
    