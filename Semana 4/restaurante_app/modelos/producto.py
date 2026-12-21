# Modelo Producto: representa un plato, bebida o artículo del restaurante

class Producto:
    """Clase que modela un producto disponible en el menú del restaurante."""

    def __init__(self, nombre: str, categoria: str, precio: float):
        # Inicialización de los atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def aplicar_descuento(self, porcentaje: float):
        """Aplica un descuento porcentual al precio del producto."""
        if 0 < porcentaje < 100:
            self.precio -= self.precio * (porcentaje / 100)

    def __str__(self) -> str:
        # Representación legible en texto del objeto Producto
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
    