# Modelo Cliente: representa a un cliente registrado en el restaurante

class Cliente:
    """Clase que modela la información básica de un cliente."""

    def __init__(self, nombre: str, telefono: str, numero_mesa: int):
        # Inicialización de los atributos del cliente
        self.nombre = nombre
        self.telefono = telefono
        self.numero_mesa = numero_mesa

    def cambiar_mesa(self, nueva_mesa: int):
        """Actualiza el número de mesa asignado al cliente."""
        self.numero_mesa = nueva_mesa

    def __str__(self) -> str:
        # Representación legible en texto del objeto Cliente
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Mesa: {self.numero_mesa}"