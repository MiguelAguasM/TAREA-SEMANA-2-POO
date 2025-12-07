#Ejemplo de ENCAPSULACIÓN: Clase CuentaBancaria

class CuentaBancaria:
    """Representa una cuenta con saldo.
    Solo puede modificarse mediante los métodos definidos."""
    
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self._saldo = saldo_inicial   # Atributo protegido

    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto

    def retirar(self, monto):
        if 0 < monto <= self._saldo:
            self._saldo -= monto

    def obtener_saldo(self):
        return self._saldo

# Uso del ejemplo
cuenta = CuentaBancaria("Miguel", 100)
cuenta.depositar(50)
cuenta.retirar(30)
print("Saldo actual:", cuenta.obtener_saldo())
