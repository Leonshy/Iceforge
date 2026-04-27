# test.py
from motor.juego import Juego

# Pasamos print e input como funciones de UI
juego = Juego(
    obtener_input=input,
    reportar=print
)

juego.iniciar()