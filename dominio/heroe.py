from dominio.personaje import Personaje

class Heroe(Personaje):
    def __init__(self, nombre: str):
        super().__init__(
            nombre=nombre,
            vida=100,
            ataque=20
        )

    def describir(self) -> str:
        return (
            f"⚔️  {self._nombre} | "
            f"Vida: {self._vida} | "
            f"Ataque: {self._ataque}"
        )