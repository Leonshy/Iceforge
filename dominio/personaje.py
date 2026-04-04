from abc import ABC, abstractmethod

class Personaje(ABC):
    def __init__(self, nombre: str, vida: int, ataque: int):
        self._nombre = nombre    # protegido: no se toca desde afuera
        self._vida = vida
        self._ataque = ataque

    # ─── Properties (getters) ───────────────────────────────
    @property
    def nombre(self):
        return self._nombre

    @property
    def vida(self):
        return self._vida

    @property
    def ataque(self):
        return self._ataque

    # ─── Métodos concretos (lógica compartida) ───────────────
    def recibir_danio(self, cantidad: int) -> int:
        """Resta daño y devuelve la vida restante."""
        danio_real = max(0, cantidad)        # no puede ser negativo
        self._vida = max(0, self._vida - danio_real)
        return self._vida

    def esta_vivo(self) -> bool:
        return self._vida > 0

    def atacar(self, objetivo: "Personaje") -> int:
        """Ataca a otro personaje y devuelve el daño causado."""
        objetivo.recibir_danio(self._ataque)
        return self._ataque

    # ─── Método abstracto (cada hijo lo implementa) ──────────
    @abstractmethod
    def describir(self) -> str:
        """Devuelve una descripción del personaje."""
        pass