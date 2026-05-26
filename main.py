from models.producto import crear_tabla_producto
from menu import menuPrincipal
from models.cliente import crear_tabla_clientes

def main():
    print("\n____ E-commerce de Ropa ___")
    print("Iniciando base de datos...")
    crear_tabla_producto()
    crear_tabla_clientes()
    menuPrincipal()
    
    
if __name__ == "__main__":
    main()
    