# dominio/enemigo.py
from dominio.personaje import Personaje
import random

class Enemigo(Personaje):
    def __init__(self, nombre: str, vida: int, ataque: int, tipo: str):
        super().__init__(nombre=nombre, vida=vida, ataque=ataque)
        self._tipo = tipo           # atributo propio de Enemigo

    @property
    def tipo(self):
        return self._tipo

    def describir(self) -> str:
        return (
            f"👾 {self._nombre} [{self._tipo}] | "
            f"Vida: {self._vida} | "
            f"Ataque: {self._ataque}"
        )


class JefeFinal(Enemigo):
    def __init__(self):
        super().__init__(
            nombre="Dragón Ancestral",
            vida=200,
            ataque=35,
            tipo="Jefe"
        )
        self._fase = 1              # atributo propio de JefeFinal

    def recibir_danio(self, cantidad: int) -> int:
        """Sobreescribe recibir_danio: cuando le queda poca vida cambia de fase."""
        vida_restante = super().recibir_danio(cantidad)
        if vida_restante <= 100 and self._fase == 1:
            self._fase = 2
            self._ataque = 50       # se vuelve más peligroso en fase 2
        return vida_restante

    def describir(self) -> str:
        return (
            f"🐉 {self._nombre} [FASE {self._fase}] | "
            f"Vida: {self._vida} | "
            f"Ataque: {self._ataque}"
        )