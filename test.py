# test.py  (borralo después de probar)
from dominio.heroe import Heroe
from dominio.enemigo import Enemigo, JefeFinal

heroe = Heroe("Arturo")
enemigo = Enemigo("Goblin", vida=50, ataque=10, tipo="Común")
jefe = JefeFinal()

print(heroe.describir())
print(enemigo.describir())
print(jefe.describir())

print("\n--- Simulando combate ---")
heroe.atacar(enemigo)
heroe.atacar(enemigo)
print(enemigo.describir())
print(f"Goblin sigue vivo: {enemigo.esta_vivo()}")

jefe.recibir_danio(110)  # lo bajamos a fase 2
print(jefe.describir())