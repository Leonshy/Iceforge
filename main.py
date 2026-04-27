# main.py

# Importamos el motor
from motor.juego import Juego

# Importamos las funciones de UI que el motor necesita
from ui.consola import reportar, obtener_input

# Punto de entrada del programa
if __name__ == "__main__":
    # Creamos el juego pasándole las funciones de UI como parámetros
    juego = Juego(
        obtener_input=obtener_input,
        reportar=reportar
    )
    # Arrancamos el juego
    juego.iniciar()