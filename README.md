# Soulbound RPG v2.0 — Mod Duo & RPG para Minecraft Horizon (Rust)

Mod completo de fantasía RPG y modo pareja para **Minecraft Horizon** (versión Rust 26.3), empaquetado sin necesidad de instalar Rust:
- **`soulbound_rpg.hmod`** (Content Mod API 0.2): **32 ítems custom**, **8 bloques mágicos/cozy**, texturas pixel-art 16×16, recetas 26.3 y traducciones ES/EN.
- **`soulbound_rpg_datapack.zip`** (Datapack 26.3): motor de VFX animados multi-tick, **10 clases**, **4 atributos RPG**, **árbol de 30 habilidades**, **24 hechizos**, **3 ranuras rápidas** y **Nivel de Vínculo de pareja (1–10)**.

## Qué incluye v2.0

### Sistema RPG profundo
- **10 Clases jugables:** *Guerrero, Mago, Sanador, Arquero, Asesino, Paladín, Nigromante, Bardo, **Druida** y **Cronomante***.
- **4 Atributos RPG distribuibles** (+2 puntos por nivel): **Fuerza** (`attack_damage`), **Inteligencia** (+12 Maná máximo), **Vitalidad** (+2 HP máximo) y **Agilidad** (+velocidad).
- **Árbol de Habilidades de 30 nodos (6 ramas × 5 niveles):** Combate, Magia, Exploración, Vínculo de Pareja, Escuela Elemental y Escuela Arcana/Definitivas — más **Pergamino de Reinicio (Respec)** para probar cualquier build.
- **24 Hechizos con VFX animados cuadro a cuadro** (organizados en 4 Escuelas + **3 Ranuras Rápidas** en tu Varita):
  - **Proyectiles reales que vuelan:** *Bola de Fuego Arcana* (estela de llamas + explosión en 3 anillos), *Lanza de Hielo*, *Orbe Gravitacional* (abre un **Agujero Negro** que succiona enemigos), *Fisura de Magma* (erupciones sísmicas en línea) y *Lluvia de Flechas* (flechas físicas cayendo del cielo).
  - **Anillos, hélices, cúpulas y definitivas:** *Nova de Hielo* (3 anillos + cristales 3D), *Salto Meteórico* (estela aérea + cráter al aterrizar), *Tormenta de Rayos* (nube tormentosa + rayos escalonados), *Rayo Encadenado*, *Santuario del Bosque* (círculo de cerezo curativo), *Burbuja Temporal* (congela enemigos y acelera a la pareja), *Torbellino de Espada* (360°), *Guardianes Espectrales* (2 lobos espectrales), *Lluvia Estelar* (6 estrellas fugaces), *Latido Compartido* y ***Fénix Dual*** (alas de fuego animadas alrededor de ambos).

### Modo Pareja & Cozy
- **Nivel de Vínculo (1→10):** Sube peleando juntos, completando retos, usando combos y enviando cartas; desbloquea auras más fuertes y corazones ambientales al estar cerca.
- **Anillo de Vínculo:** Portal de espiral de corazones para teletransportarse al otro.
- **Sistema de Rescate ("Revive"):** Al caer a ≤2 corazones quedas protegido 20s para que tu pareja te reviva.
- **Bolsa Compartida:** Comparte objetos a cualquier distancia con la mano izquierda (`F`).
- **Combo Solar-Lunar:** *Arco Lunar* marca enemigos y *Espada Solar* detona daño mágico doble.
- **Fogata Mágica de Pareja** + **Farol Estelar** + **Peluches (Gatito y Osito)** + **Cuadro de Pareja** + **Buzón de Cartas** + **4 Comidas Cozy** (*Café Especial, Pastel de Fresa, Ramen Caliente, Chocolate Caliente*).

## Instalación en Horizon Launcher (ambas PCs)
1. Descarga `soulbound_rpg.hmod` y `soulbound_rpg_datapack.zip` desde [Releases](https://github.com/Vlakolven/soulbound-rpg-horizon/releases).
2. Copia `soulbound_rpg.hmod` en `%APPDATA%\horizon\horizon-mods\` y añade `mod.soulbound_rpg:true` en `%APPDATA%\horizon\horizon-mods.txt`.
3. En la PC que aloja el mundo, copia `soulbound_rpg_datapack.zip` en `%APPDATA%\horizon\saves\<TuMundo>\datapacks\` y ejecuta `/reload`.

## Controles rápidos
- `/trigger sr_menu` o **Shift con el Grimorio RPG** → Menú completo (funciona sin OP).
- **Shift con la Varita Arcana** → Lanza el hechizo de tu ranura activa (#1, #2 o #3).
- **Shift con Reliquias:** Bastón de Escarcha (*Nova*), Reloj Cronomante (*Burbuja Temporal*), Bastón del Bosque (*Santuario*), Orbe Gravitacional (*Agujero Negro*), Tomo de Tormentas (*Rayo Encadenado*), Pluma (*Fénix Dual*), Pergamino (*Respec*).
