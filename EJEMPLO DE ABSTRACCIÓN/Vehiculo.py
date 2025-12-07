#Ejemplo de ABSTRACCIÓN: Clase Vehiculo

class Vehiculo:
    """Esta clase representa el concepto general de un vehículo.
    Solo incluye los atributos esenciales para cualquier vehículo
    sin importar su tipo."""
    
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descripcion(self):
        return f"Vehículo {self.marca} modelo {self.modelo}"

# Uso del ejemplo
auto = Vehiculo("Toyota", "Corolla")
print(auto.descripcion())
