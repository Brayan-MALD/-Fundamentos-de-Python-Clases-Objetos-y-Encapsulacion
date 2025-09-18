# prestamos_equipos_poo.py
"""
Sistema de Préstamos de Equipos (Versión POO)
"""

from datetime import datetime
import sys


class Equipo:
    """Representa un equipo con estado y su historial de préstamos."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.disponible = True
        self.historial = []  # lista de tuplas (usuario, fecha)

    def prestar(self, usuario: str) -> str:
        """Registra el préstamo del equipo."""
        if not self.disponible:
            return f"ERROR: El equipo '{self.nombre}' ya está prestado."

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.historial.append((usuario, fecha))
        self.disponible = False
        return f"CONFIRMADO: '{self.nombre}' prestado a {usuario} el {fecha}."

    def devolver(self) -> str:
        """Marca el equipo como devuelto."""
        if self.disponible:
            return f"INFO: '{self.nombre}' ya estaba disponible."

        self.disponible = True
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"CONFIRMADO: '{self.nombre}' devuelto el {fecha}."

    def mostrar_info(self) -> str:
        """Devuelve información general del equipo."""
        estado = "Disponible" if self.disponible else "Prestado"
        return f"- {self.nombre} | Estado: {estado} | Préstamos registrados: {len(self.historial)}"

    def mostrar_historial(self) -> str:
        """Muestra historial completo del equipo."""
        if not self.historial:
            return f"-- {self.nombre}: Sin préstamos registrados."
        resultado = f"-- {self.nombre} --\n"
        for i, (usuario, fecha) in enumerate(self.historial, start=1):
            resultado += f"   {i}. Usuario: {usuario} | Fecha: {fecha}\n"
        return resultado.strip()


class SistemaPrestamos:
    """Gestiona el inventario de equipos y operaciones del sistema."""

    def __init__(self):
        self.equipos = {}

    def agregar_equipo(self, nombre: str) -> str:
        if nombre in self.equipos:
            return "ERROR: El equipo ya existe."
        self.equipos[nombre] = Equipo(nombre)
        return f"CONFIRMADO: Equipo '{nombre}' agregado."

    def mostrar_equipos(self) -> None:
        if not self.equipos:
            print("No hay equipos registrados.")
            return
        print("=== Inventario de equipos ===")
        for equipo in self.equipos.values():
            print(equipo.mostrar_info())
        print()

    def registrar_prestamo(self, nombre: str, usuario: str) -> str:
        equipo = self.equipos.get(nombre)
        if not equipo:
            return "ERROR: El equipo no existe."
        return equipo.prestar(usuario)

    def devolver_equipo(self, nombre: str) -> str:
        equipo = self.equipos.get(nombre)
        if not equipo:
            return "ERROR: El equipo no existe."
        return equipo.devolver()

    def ver_historial(self) -> None:
        if not self.equipos:
            print("No hay equipos registrados.")
            return
        print("=== Historial de préstamos ===")
        for equipo in self.equipos.values():
            print(equipo.mostrar_historial())
        print()

    def menu(self):
        opciones = {
            "1": "Ver equipos disponibles",
            "2": "Registrar préstamo",
            "3": "Devolver equipo",
            "4": "Ver historial de préstamos",
            "5": "Agregar nuevo equipo",
            "6": "Salir",
        }

        while True:
            print("=== Sistema de Préstamos de Equipos ===")
            for key, value in opciones.items():
                print(f"{key}. {value}")

            opcion = input("Seleccione una opción (1-6): ").strip()

            if opcion == "1":
                self.mostrar_equipos()
            elif opcion == "2":
                self.mostrar_equipos()
                nombre = input("Nombre del equipo: ")
                usuario = input("Nombre del usuario: ")
                print(self.registrar_prestamo(nombre, usuario))
            elif opcion == "3":
                nombre = input("Nombre del equipo: ")
                print(self.devolver_equipo(nombre))
            elif opcion == "4":
                self.ver_historial()
            elif opcion == "5":
                nombre = input("Nombre del nuevo equipo: ")
                print(self.agregar_equipo(nombre))
            elif opcion == "6":
                print("Saliendo... ¡Hasta luego!")
                break
            else:
                print("Opción inválida.")

            input("Presiona Enter para continuar...\n")


if __name__ == "__main__":
    sistema = SistemaPrestamos()

    # Inventario inicial
    sistema.agregar_equipo("Laptop A")
    sistema.agregar_equipo("Proyector X")
    sistema.agregar_equipo("Tablet Z")

    try:
        sistema.menu()
    except KeyboardInterrupt:
        print("\nPrograma interrumpido. Saliendo...")
        sys.exit(0)
