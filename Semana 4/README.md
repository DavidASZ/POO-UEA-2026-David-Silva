# Sistema de Gestión de Restaurante (POO en Python)

**Estudiante:** David Alejandro Silva Zambrano  
**Asignatura:** Programación Orientada a Objetos  
**Institución:** Universidad Estatal Amazónica (UEA)  
**Semana:** 4 - Organización modular de un proyecto Python  

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión para un restaurante (**Sabores de la Amazonía**) aplicando los fundamentos de la Programación Orientada a Objetos (POO) en Python. El sistema permite modelar productos del menú y clientes, así como administrarlos mediante un servicio centralizado, utilizando constructores (`__init__`), métodos propios, el método especial `__str__()` e importaciones entre módulos.

## Estructura del proyecto
```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Clase Producto (entidad del menú)
│   └── cliente.py       # Clase Cliente (entidad del consumidor)
├── servicios/
│   └── restaurante.py   # Clase Restaurante (gestión de productos y clientes)
└── main.py              # Punto de entrada del programa
