# Soulbound RPG — Mod Duo & RPG para Minecraft Horizon (Rust)

Mod completo para jugar en pareja en **Minecraft Horizon** (versión Rust 26.3), sin necesidad de instalar Rust localmente:
- **`soulbound_rpg.hmod`** (Content Mod oficial API 0.2): 25 ítems custom, 6 bloques decorativos/RPG, texturas pixel-art 16×16, recetas y traducciones en Español e Inglés.
- **`soulbound_rpg_datapack.zip`** (Datapack 26.3): toda la lógica RPG, clases, árbol de habilidades, hechizos y modo pareja.

## Qué incluye

### Sistema RPG completo
- **XP, Niveles, Puntos de Habilidad (SP), Maná y HUD** en la barra inferior (`Nivel | XP | Maná | SP | ♥ Juntos`).
- **8 Clases jugables** (cada una con estadísticas, pasiva, equipamiento y hechizo insignia):
  1. **Guerrero** — Tanque cuerpo a cuerpo (+6 HP, Resistencia, *Grito de Guerra*)
  2. **Mago** — Arcano (+60 Maná máximo, regen rápida, *Bola de Fuego*)
  3. **Sanador** — Soporte vital (+20 Maná, *Luz Curativa* para ambos)
  4. **Arquero** — Movilidad y marca lunar (Velocidad, *Lluvia de Flechas*)
  5. **Asesino** — Sigilo y ráfaga (Velocidad II agachado, *Paso Sombrío*)
  6. **Paladín** — Protector sagrado (+4 HP, Armadura extra, *Égida Sagrada*)
  7. **Nigromante** — Magia oscura y robo de vida (*Cosecha de Almas*)
  8. **Bardo** — Aura de pareja ampliada a 35 bloques (*Melodía Estelar*)
- **Árbol de Habilidades (5 ramas, 20 nodos):** Combate, Magia, Exploración, Vínculo de Pareja y Hechizos Épicos.
- **14 Hechizos activos:** *Impulso Arcano, Destello Solar, Grito de Guerra, Bola de Fuego, Luz Curativa, Lluvia de Flechas, Paso Sombrío, Égida Sagrada, Cosecha de Almas, Melodía Estelar, Tormenta de Rayos, Nova de Hielo, Salto Meteórico* y la definitiva de pareja ***Fénix Dual***.

### Modo Pareja & Cozy
- **Anillo de Vínculo:** Shift con el anillo te teletransporta al lado de tu pareja con partículas de corazones.
- **Aura de Pareja:** Al estar a ≤20 bloques (≤35 con Bardo), ambos ganan Regeneración (y Fuerza con el árbol).
- **Sistema de Rescate ("Revive"):** Al caer a ≤2 corazones entras en estado *Derribado* (20s protegido) y tu pareja puede acercarse a ≤3.5 bloques para revivirte.
- **Bolsa Compartida:** Pon un objeto en tu mano izquierda (`F`) + Shift con la Bolsa para guardarlo; tu pareja lo retira con Shift desde cualquier distancia.
- **Combo Solar-Lunar:** El **Arco Lunar** marca enemigos y la **Espada Solar** detona un golpe combo mágico extra.
- **Retos Diarios en Pareja:** 6 retos rotativos compartidos con recompensa de XP y Cristales de Maná.
- **Comidas Favoritas Cozy:** *Café Especial, Pastel de Fresa, Ramen Caliente, Chocolate Caliente* y *Poción de Maná* con buffs RPG.
- **Decoración & Cartas:** *Altar de Clases, Bloque de Cristal de Maná, Peluche de Gatito, Peluche de Osito, Cuadro de Pareja, Buzón de Cartas* y *Cartas de Amor*.

## Cómo instalar en Horizon Launcher (para ti y tu novia)

1. Descarga `soulbound_rpg.hmod` y `soulbound_rpg_datapack.zip` (desde `dist/` o desde **GitHub Releases / Actions**).
2. **Content Mod (ambas PCs):**
   - Copia `soulbound_rpg.hmod` en la carpeta `horizon-mods/` de tu instancia de Horizon (en Windows: `%APPDATA%\horizon\horizon-mods\`).
   - Abre `%APPDATA%\horizon\horizon-mods.txt` y agrega esta línea:
     ```text
     mod.soulbound_rpg:true
     ```
3. **Datapack (en el mundo donde juegan):**
   - Copia `soulbound_rpg_datapack.zip` dentro de la carpeta `datapacks/` del mundo (en `%APPDATA%\horizon\saves\<TuMundo>\datapacks\`).
   - Dentro del mundo, ejecuta `/reload` (o vuelve a abrir el mundo).

## Controles rápidos dentro del juego
- **Abrir Menú RPG completo:** escribe `/trigger sr_menu` o sostén el **Grimorio RPG** y pulsa **Shift** (funciona incluso sin OP).
- **Lanzar hechizo equipado:** sostén la **Varita Arcana** y pulsa **Shift**.
- **Teletransporte a tu pareja:** sostén el **Anillo de Vínculo** y pulsa **Shift**.
- **Bolsa Compartida:** objeto en mano izquierda (`F`) + **Shift** sosteniendo la **Bolsa Compartida**.
- **Altar de Clases:** agáchate encima del bloque **Altar de Clases Soulbound**.

## Compilar localmente (solo Python 3, cero Rust)
```bash
python scripts/generate_assets.py
python scripts/generate_datapack.py
python scripts/build_and_verify.py
```
