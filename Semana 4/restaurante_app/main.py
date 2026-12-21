# Archivo principal: punto de arranque del sistema de gestión de restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creación del servicio principal
    mi_restaurante = Restaurante("Sabores de la Amazonía")

    # Creación de objetos Producto (modelos)
    plato1 = Producto("Maito de Tilapia", "Plato fuerte", 8.50)
    plato2 = Producto("Seco de Pollo", "Plato fuerte", 6.00)
    bebida1 = Producto("Jugo de Guayusa", "Bebida", 2.00)

    # Aplicación de un método de modelo
    plato2.aplicar_descuento(10)

    # Creación de objetos Cliente (modelos)
    cliente1 = Cliente("David Silva", "0991234567", 4)
    cliente2 = Cliente("María Pérez", "0987654321", 2)

    # Registro de productos y clientes en el servicio
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Visualización organizada en consola
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()