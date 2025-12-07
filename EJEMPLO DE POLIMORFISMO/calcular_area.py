#Ejemplo de POLIMORFISMO: Método calcular_area

class Figura:
    """Clase base con un método que será redefinido."""
    def calcular_area(self):
        return 0

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.1416 * (self.radio ** 2)

class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def calcular_area(self):
        return self.ancho * self.alto

# Uso del ejemplo polimórfico
figuras = [
    Circulo(5),
    Rectangulo(4, 6)
]

for f in figuras:
    print("Área calculada:", f.calcular_area())
