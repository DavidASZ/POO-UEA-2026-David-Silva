# Servicio Restaurante: gestiona las operaciones principales del sistema

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Clase encargada de administrar los productos y clientes del restaurante."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.menu = []       # Lista para almacenar objetos Producto
        self.clientes = []   # Lista para almacenar objetos Cliente

    def agregar_producto(self, producto: Producto):
        """Registra un nuevo producto en el menú."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente):
        """Registra un nuevo cliente en el sistema."""
        self.clientes.append(cliente)

    def mostrar_menu(self):
        """Muestra en consola todos los productos registrados."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.menu:
            print("No hay productos registrados.")
        for i, producto in enumerate(self.menu, start=1):
            print(f"{i}. {producto}")

    def mostrar_clientes(self):
        """Muestra en consola todos los clientes registrados."""
        print(f"\n--- Clientes registrados en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        for i, cliente in enumerate(self.clientes, start=1):
            print(f"{i}. {cliente}")