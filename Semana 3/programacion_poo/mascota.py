# Módulo mascota.py: definición de la clase Mascota (POO)


class Mascota:
    """Representa una mascota mediante abstracción de sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        """Constructor que inicializa los atributos básicos de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los atributos de la mascota."""
        print("\n--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print("---------------------------------")

    def hacer_sonido(self):
        """Emite un sonido representativo según la especie de la mascota."""
        especie_lower = self.especie.lower()

        if especie_lower == "perro":
            sonido = "¡Guau, guau!"
        elif especie_lower == "gato":
            sonido = "¡Miau!"
        elif especie_lower in ("ave", "pajaro", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "emite un sonido característico."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")