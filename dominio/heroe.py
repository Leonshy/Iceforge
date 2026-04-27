# dominio/heroe.py
from dominio.personaje import Personaje
import random

class Heroe(Personaje):
    def __init__(self, nombre: str):
        super().__init__(nombre=nombre, vida=100, ataque=20)
        # Tasa de éxito del esquive del héroe
        self._tasa_esquive = 60
        # Contador de decisiones correctas consecutivas
        self._racha = 0
        # Flag que indica si la racha especial está disponible
        self._racha_disponible = False
        # Acumula el daño que el héroe se ahorró durante la racha
        self._danio_acumulado_racha = 0

    # ─── Properties ─────────────────────────────────────────
    @property
    def racha_disponible(self):
        return self._racha_disponible

    @property
    def racha(self):
        return self._racha

    # ─── Métodos de esquive ──────────────────────────────────
    def intentar_esquive(self) -> bool:
        """Resuelve si el esquive del héroe fue exitoso."""
        tirada = random.randint(1, 100)
        return tirada <= self._tasa_esquive

    # ─── Métodos de racha ────────────────────────────────────
    def registrar_acierto(self, danio_ahorrado: int = 0) -> None:
        """
        Registra una decisión correcta del jugador.
        danio_ahorrado es el daño que no recibió gracias a su decisión.
        """
        # Sumamos 1 al contador de racha
        self._racha += 1
        # Acumulamos el daño ahorrado para la recuperación de vida
        self._danio_acumulado_racha += danio_ahorrado
        # Si llegamos a 3 aciertos consecutivos, desbloqueamos la racha
        if self._racha >= 3:
            self._racha_disponible = True

    def _resetear_racha(self) -> None:
        """Resetea todos los valores de racha."""
        self._racha = 0
        self._racha_disponible = False
        self._danio_acumulado_racha = 0

    def gastar_racha_ataque(self) -> int:
        """
        Gasta la racha para un ataque especial.
        Devuelve el multiplicador de daño.
        """
        self._resetear_racha()
        # El ataque especial hace el doble de daño
        return self._ataque * 2

    def gastar_racha_vida(self) -> int:
        """
        Gasta la racha para recuperar vida acumulada.
        Devuelve la cantidad de vida recuperada.
        """
        # Guardamos cuánta vida vamos a recuperar antes de resetear
        vida_recuperada = self._danio_acumulado_racha
        self._resetear_racha()
        # Recuperamos la vida sin pasarnos del máximo de 100
        self._vida = min(100, self._vida + vida_recuperada)
        return vida_recuperada

    def describir(self) -> str:
        # Mostramos la racha actual junto al estado del héroe
        racha_str = f" | Racha: {self._racha}/3 🔥" if self._racha > 0 else ""
        especial_str = " | ⚡ ESPECIAL DISPONIBLE" if self._racha_disponible else ""
        return (
            f"⚔️  {self._nombre} | "
            f"Vida: {self._vida}"
            f"{racha_str}"
            f"{especial_str}"
        )