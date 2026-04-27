# dominio/enemigo.py
from dominio.personaje import Personaje
import random

class Enemigo(Personaje):
    def __init__(self, nombre: str, vida: int, ataque: int, tipo: str,
                 prob_ataque: int, tasa_esquive: int):
        super().__init__(nombre=nombre, vida=vida, ataque=ataque)
        self._tipo = tipo
        # Probabilidad de que el enemigo decida atacar este turno
        self._prob_ataque = prob_ataque
        # Probabilidad de que el esquive del enemigo sea exitoso
        self._tasa_esquive = tasa_esquive

    @property
    def tipo(self):
        return self._tipo

    def decidir_accion(self) -> str:
        """
        Decide si el enemigo ataca o esquiva este turno.
        Devuelve 'ataca' o 'esquiva'.
        """
        # Tiramos un número aleatorio y lo comparamos con la probabilidad de ataque
        tirada = random.randint(1, 100)
        if tirada <= self._prob_ataque:
            return "ataca"
        else:
            return "esquiva"

    def intentar_esquive(self) -> bool:
        """
        Resuelve si el esquive del enemigo fue exitoso.
        Devuelve True si esquivó, False si falló.
        """
        # Tiramos un número aleatorio y lo comparamos con la tasa de éxito
        tirada = random.randint(1, 100)
        return tirada <= self._tasa_esquive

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
            tipo="Jefe",
            prob_ataque=70,      # fase 1: ataca 70% del tiempo
            tasa_esquive=35      # fase 1: 35% de éxito al esquivar
        )
        self._fase = 1
        self._turno = 0

    def recibir_danio(self, cantidad: int) -> int:
        """Cambia de fase cuando la vida baja de 100."""
        vida_restante = super().recibir_danio(cantidad)
        if vida_restante <= 100 and self._fase == 1:
            self._fase = 2
            self._ataque = 50
            # En fase 2 cambiamos los porcentajes a más agresivo
            self._prob_ataque = 90
            self._tasa_esquive = 15
        return vida_restante

    def describir(self) -> str:
        return (
            f"🐉 {self._nombre} [FASE {self._fase}] | "
            f"Vida: {self._vida} | "
            f"Ataque: {self._ataque}"
        )