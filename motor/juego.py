# Importamos las clases del dominio y el motor que necesitamos
from dominio.heroe import Heroe
from dominio.sala import crear_salas
from motor.combate import Combate
# Importamos limpiar_pantalla de la UI para mejorar la experiencia visual
from ui.consola import limpiar_pantalla

class Juego:
    def __init__(self, obtener_input, reportar):
        """
        - obtener_input: función de UI para pedir datos al jugador
        - reportar: función de UI para mostrar mensajes
        """
        # Guardamos las funciones de UI como atributos para usarlas en todo el juego
        self._obtener_input = obtener_input
        self._reportar = reportar
        # El héroe empieza como None, se crea cuando el jugador ingresa su nombre
        self._heroe = None
        # Creamos todas las salas del juego usando la función del dominio
        self._salas = crear_salas()

    # ─── Método público: punto de entrada del juego ──────────
    def iniciar(self) -> None:
        """Arranca el juego: muestra bienvenida y lanza el loop."""
        # Limpiamos la pantalla antes de mostrar el título
        limpiar_pantalla()
        # Mostramos el título del juego
        self._reportar("=" * 40)
        self._reportar("   ⚔️   RPG de Consola   ⚔️")
        self._reportar("=" * 40)

        # Pedimos el nombre del héroe al jugador
        nombre = self._obtener_input("Ingresá el nombre de tu héroe: ")

        # Creamos la instancia del héroe con el nombre ingresado
        self._heroe = Heroe(nombre)
        self._reportar(f"\n¡Bienvenido, {self._heroe.nombre}! Tu aventura comienza.\n")

        # Lanzamos el loop principal del juego
        self._jugar()

    # ─── Loop principal ──────────────────────────────────────
    def _jugar(self) -> None:
        """Recorre las salas y gestiona cada combate."""
        # Iteramos sobre cada sala con su índice para saber si es la última
        for i, sala in enumerate(self._salas):

            # Limpiamos la pantalla al entrar a cada sala nueva
            limpiar_pantalla()
            # Mostramos la descripción de la sala actual
            self._reportar("\n" + "─" * 40)
            self._reportar(f"Sala {i + 1} de {len(self._salas)}")
            self._reportar(sala.descripcion)
            self._reportar(f"Enemigo: {sala.enemigo.describir()}")
            self._reportar("─" * 40)

            # Creamos el combate pasándole las funciones de UI
            combate = Combate(self._heroe, sala.enemigo)

            # Ejecutamos el combate y guardamos el resultado
            resultado = combate.ejecutar(
                obtener_comando=self._pedir_comando,
                reportar=self._reportar
            )

            # Procesamos el resultado del combate
            if resultado == "victoria":
                # Marcamos la sala como completada en el dominio
                sala.completar()
                self._reportar(f"\n✅ ¡Derrotaste al {sala.enemigo.nombre}!")
                self._reportar(f"⚔️  {self._heroe.describir()}")

                # Si es la última sala, el jugador ganó el juego
                if i == len(self._salas) - 1:
                    self._fin_victoria()
                    return

            elif resultado == "derrota":
                # El héroe murió, terminamos el juego
                self._fin_derrota()
                return

            elif resultado == "huida":
                # El héroe huyó, terminamos el juego
                self._fin_huida()
                return

    # ─── Métodos privados de fin de juego ────────────────────
    def _fin_victoria(self) -> None:
        """Muestra el mensaje de victoria final."""
        self._reportar("\n" + "=" * 40)
        self._reportar("🏆 ¡VICTORIA! Completaste todas las salas.")
        self._reportar("=" * 40)

    def _fin_derrota(self) -> None:
        """Muestra el mensaje de derrota."""
        self._reportar("\n" + "=" * 40)
        self._reportar(f"💀 {self._heroe.nombre} cayó en combate. Fin del juego.")
        self._reportar("=" * 40)

    def _fin_huida(self) -> None:
        """Muestra el mensaje de huida."""
        self._reportar("\n" + "=" * 40)
        self._reportar(f"🏃 {self._heroe.nombre} abandonó la aventura.")
        self._reportar("=" * 40)

    # ─── Método privado para pedir comando de combate ────────
    def _pedir_comando(self) -> str:
        """Muestra los comandos disponibles según el estado del héroe."""
        # Comandos siempre disponibles
        comandos = f"\n[A] Atacar ({self._heroe.ataque} dmg)  [E] Esquivar  [H] Huir"
    
        # Agregamos F y R solo si la racha está disponible
        if self._heroe.racha_disponible:
            comandos += f"  [F] Especial ({self._heroe.ataque * 2} dmg)  [R] Recuperar vida"
    
        comandos += " → "
        return self._obtener_input(comandos).upper().strip()