# motor/combate.py
from dominio.heroe import Heroe
from dominio.enemigo import Enemigo, JefeFinal

class Combate:
    def __init__(self, heroe: Heroe, enemigo: Enemigo):
        self._heroe = heroe
        self._enemigo = enemigo
        self._huyo = False

    @property
    def huyo(self):
        return self._huyo

    def ejecutar(self, obtener_comando, reportar) -> str:
        """Corre el loop de combate hasta que alguien muera o el héroe huya."""
        while self._heroe.esta_vivo() and self._enemigo.esta_vivo() and not self._huyo:

            # Mostramos el estado actual antes de cada turno
            reportar(f"\n{self._heroe.describir()}")
            reportar(f"{self._enemigo.describir()}")

            # El enemigo decide su acción este turno
            accion_enemigo = self._enemigo.decidir_accion()

            # Pedimos el comando al jugador
            comando = obtener_comando()

            # ─── Ataque normal ───────────────────────────────
            if comando == "A":
                self._resolver_ataque(accion_enemigo, reportar)

            # ─── Esquive ─────────────────────────────────────
            elif comando == "E":
                self._resolver_esquive(accion_enemigo, reportar)

            # ─── Ataque especial (requiere racha) ────────────
            elif comando == "F":
                if self._heroe.racha_disponible:
                    # Gastamos la racha y obtenemos el daño especial
                    danio_especial = self._heroe.gastar_racha_ataque()
                    self._enemigo.recibir_danio(danio_especial)
                    reportar(f"⚡ ¡ATAQUE ESPECIAL! {self._heroe.nombre} golpeó por {danio_especial} de daño.")
                    reportar(f"👾 {self._enemigo.nombre} | Vida restante: {self._enemigo.vida}")
                else:
                    # No tiene racha acumulada todavía
                    reportar(f"❌ No tenés racha acumulada. Necesitás {3 - self._heroe.racha} aciertos más.")

            # ─── Recuperar vida (requiere racha) ─────────────
            elif comando == "R":
                if self._heroe.racha_disponible:
                    # Gastamos la racha y recuperamos la vida acumulada
                    vida_recuperada = self._heroe.gastar_racha_vida()
                    reportar(f"💚 ¡RECUPERACIÓN! {self._heroe.nombre} recuperó {vida_recuperada} de vida.")
                    reportar(f"⚔️  {self._heroe.nombre} | Vida: {self._heroe.vida}")
                else:
                    reportar(f"❌ No tenés racha acumulada. Necesitás {3 - self._heroe.racha} aciertos más.")

            # ─── Huir ─────────────────────────────────────────
            elif comando == "H":
                self._huyo = True
                reportar(f"🏃 {self._heroe.nombre} huyó del combate.")

            else:
                reportar("Comando inválido. Usá A, E, F, R o H.")

        return self._determinar_resultado()

    # ─── Resolver turno de ataque ────────────────────────────
    def _resolver_ataque(self, accion_enemigo: str, reportar) -> None:
        """Resuelve el turno cuando el héroe decide atacar."""

        if accion_enemigo == "ataca":
            # Ambos atacan: ambos reciben daño
            danio_hecho = self._heroe.atacar(self._enemigo)
            danio_recibido = self._enemigo.atacar(self._heroe)
            reportar(f"⚔️  {self._heroe.nombre} atacó por {danio_hecho} de daño.")
            reportar(f"💥 {self._enemigo.nombre} contraatacó por {danio_recibido} de daño.")
            reportar(f"⚔️  {self._heroe.nombre} | Vida restante: {self._heroe.vida}")
            reportar(f"👾 {self._enemigo.nombre} | Vida restante: {self._enemigo.vida}")
            # Acierto: atacaste y el enemigo también atacó, provocaste daño
            self._heroe.registrar_acierto(danio_ahorrado=0)

        elif accion_enemigo == "esquiva":
            # El enemigo intenta esquivar
            esquive_exitoso = self._enemigo.intentar_esquive()
            if esquive_exitoso:
                # El enemigo esquivó, nadie recibe daño
                reportar(f"💨 {self._enemigo.nombre} esquivó tu ataque.")
            else:
                # El enemigo no esquivó, solo él recibe daño
                danio_hecho = self._heroe.atacar(self._enemigo)
                reportar(f"⚔️  {self._heroe.nombre} atacó por {danio_hecho} de daño.")
                reportar(f"👾 {self._enemigo.nombre} | Vida restante: {self._enemigo.vida}")
                # Acierto: atacaste y el enemigo no logró esquivar
                self._heroe.registrar_acierto(danio_ahorrado=0)

    # ─── Resolver turno de esquive ───────────────────────────
    def _resolver_esquive(self, accion_enemigo: str, reportar) -> None:
        """Resuelve el turno cuando el héroe decide esquivar."""

        if accion_enemigo == "ataca":
            # El héroe intenta esquivar el ataque
            esquive_exitoso = self._heroe.intentar_esquive()
            if esquive_exitoso:
                # Esquivó exitosamente, acumula el daño que se ahorró
                reportar(f"💨 {self._heroe.nombre} esquivó el ataque de {self._enemigo.nombre}.")
                # Acierto: el enemigo atacó y esquivaste, acumulás el daño ahorrado
                self._heroe.registrar_acierto(danio_ahorrado=self._enemigo.ataque)
            else:
                # El esquive falló, recibe daño igual
                danio_recibido = self._enemigo.atacar(self._heroe)
                reportar(f"😬 {self._heroe.nombre} intentó esquivar pero falló.")
                reportar(f"💥 {self._enemigo.nombre} atacó por {danio_recibido} de daño.")
                reportar(f"⚔️  {self._heroe.nombre} | Vida restante: {self._heroe.vida}")
                # Acierto igual: la decisión fue correcta aunque el esquive falló
                self._heroe.registrar_acierto(danio_ahorrado=0)

        elif accion_enemigo == "esquiva":
            # Ambos esquivan, nadie recibe daño
            reportar(f"🛡️  Ambos esquivaron. Nadie recibió daño.")

    # ─── Determinar resultado final ──────────────────────────
    def _determinar_resultado(self) -> str:
        if self._huyo:
            return "huida"
        elif not self._enemigo.esta_vivo():
            return "victoria"
        else:
            return "derrota"