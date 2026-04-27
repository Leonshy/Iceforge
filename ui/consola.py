# ui/consola.py
import os  # Lo necesitamos para limpiar la pantalla

def reportar(mensaje: str) -> None:
    """Imprime un mensaje en la consola."""
    print(mensaje)

def obtener_input(mensaje: str) -> str:
    """Muestra un mensaje y devuelve lo que escribe el jugador."""
    # strip() elimina espacios accidentales al inicio y al final
    return input(mensaje).strip()

def mostrar_separador() -> None:
    """Imprime una línea visual de separación."""
    print("\n" + "─" * 40 + "\n")

def limpiar_pantalla() -> None:
    """Limpia la terminal. Funciona en Mac, Linux y Windows."""
    # 'nt' es el nombre interno de Windows, cualquier otro es Mac o Linux
    os.system("cls" if os.name == "nt" else "clear")