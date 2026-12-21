# Programa 2: Gestión de mascotas con Programación Orientada a Objetos (POO)
# Importa la clase Mascota desde mascota.py, crea objetos y ejecuta sus métodos.

from mascota import Mascota


def main():
    """Función principal que instancia objetos Mascota y prueba sus métodos."""
    print("=== Registro de Mascotas (Programación Orientada a Objetos) ===")

    # Creación de dos objetos (instancias) a partir de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Uso de los métodos con el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Uso de los métodos con el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()