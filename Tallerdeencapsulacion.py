class CuentaBancaria:
    def __init__(self, titular: str, saldo: float = 0.0):
        self._titular = titular
        if saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = saldo

    # Propiedad titular (solo lectura)
    @property
    def titular(self):
        return self._titular

    # Propiedad saldo (lectura y escritura con validación)
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, nuevo_saldo):
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = nuevo_saldo

    # Método para depositar dinero
    def depositar(self, cantidad: float) -> bool:
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    # Método para retirar dinero
    def retirar(self, cantidad: float) -> bool:
        if 0 < cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False


# ---------------- Ejemplo de uso ----------------
if __name__ == "__main__":
    cuenta = CuentaBancaria("Juan", 100)

    print("Titular:", cuenta.titular)   # Solo lectura
    print("Saldo inicial:", cuenta.saldo)

    # Depósitos
    if cuenta.depositar(50):
        print("Depósito exitoso. Nuevo saldo:", cuenta.saldo)
    else:
        print("Depósito fallido.")

    # Retiros
    if cuenta.retirar(30):
        print("Retiro exitoso. Nuevo saldo:", cuenta.saldo)
    else:
        print("Retiro fallido. Saldo insuficiente.")

    # Intentar retirar más de lo que hay
    if cuenta.retirar(200):
        print("Retiro exitoso.")
    else:
        print("Retiro fallido. Saldo insuficiente.")

    # Probar restricción de saldo negativo
    try:
        cuenta.saldo = -500
    except ValueError as e:
        print("Error:", e)
