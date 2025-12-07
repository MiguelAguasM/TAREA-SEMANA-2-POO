#Ejemplo de HERENCIA: Clase Animal - Perro y Gato

class Animal:
    """Clase que representa un animal genérico."""
    
    def __init__(self, nombre):
        self.nombre = nombre

    def sonido(self):
        return "Sonido genérico"

class Perro(Animal):
    """Clase derivada que hereda de Animal"""
    def sonido(self):
        return "Guau guau"

class Gato(Animal):
    """Clase derivada que hereda de Animal"""
    def sonido(self):
        return "Miau miau"

# Uso del ejemplo
p = Perro("Dogui")
g = Gato("Misu")

print(p.nombre, "hace:", p.sonido())
print(g.nombre, "hace:", g.sonido())
