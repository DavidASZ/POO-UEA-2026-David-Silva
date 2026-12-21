class Estudiante:
    """Clase que representa a un estudiante universitario."""

    def __init__(self, nombre, carrera, semestre, promedio):
        # Atributos de la clase
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.promedio = promedio

    def mostrar_informacion(self):
        """Muestra los datos principales del estudiante."""
        print("-" * 40)
        print(f"Estudiante : {self.nombre}")
        print(f"Carrera    : {self.carrera}")
        print(f"Semestre   : {self.semestre}")
        print(f"Promedio   : {self.promedio:.2f}")

    def actualizar_promedio(self, nuevo_promedio):
        """Actualiza el promedio del estudiante validando el rango (0 a 10)."""
        if 0 <= nuevo_promedio <= 10:
            self.promedio = nuevo_promedio
            print(f"Promedio de {self.nombre} actualizado a {self.promedio:.2f}.")
        else:
            print("Error: el promedio debe estar entre 0 y 10.")

    def verificar_aprobacion(self):
        """Indica si el estudiante aprueba el semestre (mínimo 7.0)."""
        if self.promedio >= 7.0:
            print(f"Estado     : {self.nombre} está APROBADO.")
        else:
            print(f"Estado     : {self.nombre} está en REPROBADO / SUPLETORIO.")


# Creación de al menos dos objetos a partir de la clase Estudiante
if __name__ == "__main__":
    estudiante1 = Estudiante("David Silva", "Tecnologías de la Información", 2, 8.5)
    estudiante2 = Estudiante("María López", "Tecnologías de la Información", 2, 6.4)

    # Uso de los métodos con el primer objeto
    estudiante1.mostrar_informacion()
    estudiante1.verificar_aprobacion()

    # Uso de los métodos con el segundo objeto
    estudiante2.mostrar_informacion()
    estudiante2.verificar_aprobacion()

    # Ejemplo de actualización de atributo mediante método
    print("\n--- Actualizando calificación ---")
    estudiante2.actualizar_promedio(7.6)
    estudiante2.mostrar_informacion()
    estudiante2.verificar_aprobacion()
    