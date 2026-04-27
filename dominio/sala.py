# dominio/sala.py

# Importamos Enemigo y JefeFinal porque crear_salas los necesita
from dominio.enemigo import Enemigo, JefeFinal

class Sala:
    def __init__(self, descripcion: str, enemigo: Enemigo):
        self._descripcion = descripcion
        self._enemigo = enemigo
        self._completada = False

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def enemigo(self):
        return self._enemigo

    @property
    def completada(self):
        return self._completada

    def tiene_enemigo_vivo(self) -> bool:
        return self._enemigo.esta_vivo()

    def completar(self) -> None:
        self._completada = True

    def describir(self) -> str:
        estado = "✅ Completada" if self._completada else "⚔️  Pendiente"
        return (
            f"{self._descripcion}\n"
            f"Enemigo: {self._enemigo.describir()}\n"
            f"Estado: {estado}"
        )


# Función que construye y devuelve todas las salas del juego en orden
def crear_salas() -> list:
    return [
        Sala(
            descripcion="🌲 Un bosque oscuro. El suelo cruje bajo tus pies.",
            enemigo=Enemigo("Goblin", vida=50, ataque=10, tipo="Común",
                           prob_ataque=80, tasa_esquive=30)
        ),
        Sala(
            descripcion="🏚️  Una aldea abandonada. Algo se mueve entre las sombras.",
            enemigo=Enemigo("Esqueleto", vida=70, ataque=15, tipo="No-muerto",
                           prob_ataque=70, tasa_esquive=40)
        ),
        Sala(
            descripcion="⛏️  Una mina profunda. El aire huele a azufre.",
            enemigo=Enemigo("Troll", vida=90, ataque=20, tipo="Bestia",
                           prob_ataque=90, tasa_esquive=20)
        ),
        Sala(
            descripcion="🏰 La cima de una torre en ruinas. El cielo arde.",
            enemigo=JefeFinal()
        ),
    ]