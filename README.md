# 🎮 3 en Raya – Ultimate Edition  
Juego desarrollado en **BluePanda** y compilado a **Python** utilizando la librería **Pygame**, junto con elementos visuales creados mediante **IA**, recursos gráficos externos y música libre de derechos.

---
<div align="center"><a href="LICENSE.md"><img src="assets/icos/License.png" width="200" style="filter: invert(100%);"></a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="docs/LICENSE.md"><img src="assets/icos/MIT-license.png" width="200" style="filter: invert(100%);"></a></div>

---

## 📌 Descripción del Proyecto  
**3 en Raya – Ultimate Edition** es una versión ampliada y visualmente mejorada del clásico juego Tic Tac Toe. Incluye animaciones, tienda interna, sistema de vidas, monedas, sonidos personalizados y una interfaz moderna. El jugador compite contra una IA simple por turnos, acumulando rachas de victorias y gestionando recursos para continuar jugando.

## 📸 Capturas
<div align="center">
  <img src="assets/Recursos/Menu.png" width="250" alt="Menú Principal">
  <img src="assets/Recursos/Game.png" width="250" alt="Partida">
  <img src="assets/Recursos/Tienda.png" width="250" alt="Tienda">
</div>

---

## 🧠 Tecnologías Utilizadas  
- **Python 3**  
- **Pygame** para gráficos, sonido y control del juego  
- **BluePanda** (tu lenguaje propio) para partes del diseño o lógica complementaria  
- **Inteligencia Artificial** para:
  - Corrección de errores y depuración del código  
  - Optimización de funciones y estructura del proyecto  
  - Generación y mejora de documentación  
  - Creación de algunas imágenes utilizadas en el juego  
  - Revisión y pulido general del proyecto  

---

## 🎨 Recursos Multimedia  
El proyecto utiliza una combinación de recursos:

### **Imágenes**
- Parte de los elementos visuales fueron **generados con IA**.  
- Otros fueron obtenidos de internet y adaptados para el juego.  
- El tablero, fichas, botones y HUD se escalan automáticamente para mantener calidad visual.

### **Música y Sonidos**
- Música de fondo y efectos de sonido provenientes de **pixabay.com**, libres de derechos.  
- Sistema de sonido integrado con:
  - Música en loop  
  - Efectos para clics, errores y recompensas  

---

## 🕹️ Características del Juego  
### ✔️ Menú Principal  
- Jugar  
- Tienda  
- Salir  

### ✔️ Sistema de Vidas  
- El jugador comienza con **3 vidas**  
- Pierde una vida al perder una partida  
- Puede comprar vidas adicionales en la tienda  

### ✔️ Sistema de Monedas  
- Se inicia con **200 monedas**  
- Se ganan monedas al ganar partidas  
- Se gastan en la tienda  

### ✔️ Tienda  
- Compra de vidas extra  
- Interfaz visual clara y animada  

### ✔️ IA del Juego  
- La máquina realiza movimientos aleatorios válidos  
- Turnos alternados entre jugador (X) y máquina (O)  
- Detección de ganador, perdedor o empate  

### ✔️ Animación de Inicio  
- Se ejecuta mediante `Anim.play_intro()` antes de iniciar el juego  

---

## 🧩 Estructura del Código  
El archivo principal contiene:

### **Clase `Game`**
Encargada de gestionar:
- Estados del juego (MENU, PLAYING, SHOP)  
- Carga de recursos  
- Renderizado de pantallas  
- Lógica del tablero  
- IA del oponente  
- Sistema de monedas y vidas  
- Eventos del jugador  

### **Funciones principales**
- `load_all_assets()` → carga imágenes, sonidos y música  
- `reset_match()` → reinicia el tablero  
- `draw_menu()`, `draw_shop()`, `draw_playing()` → dibujan cada pantalla  
- `machine_move()` → IA del juego  
- `get_winner()` → determina el ganador  
- `handle_events()` → gestiona clics y acciones  
- `run()` → bucle principal del juego  

---

## 📁 Estructura Recomendada de Carpetas  
```
/Proyecto
│── main.py
│── Anim.py
│── assets/
│     ├── items/
│     ├── Buttons/
│     ├── sounds/
│     └── music/
```

---

## 🤖 Uso de IA en el Proyecto  
La inteligencia artificial fue utilizada de forma significativa en este proyecto:

- Para **corregir errores**, depurar funciones y mejorar la estabilidad del juego.  
- Para **optimizar el código**, reorganizarlo y hacerlo más legible.  
- Para **crear y mejorar la documentación completa**, incluyendo esta sección.  
- Para **generar algunas imágenes** utilizadas en el juego.  
- Para **pulir textos, interfaz y elementos visuales**.  

---

## 📜 Licencias y Créditos  
- Música y efectos de sonido: **pixabay.com**  
- Imágenes: mezcla de recursos generados por IA y recursos externos libres o modificados  
- Código desarrollado por **Amin**, con apoyo de herramientas de IA  

---

## 🚀 Ejecución del Juego  
Asegúrate de tener instalado Pygame:

```
pip install pygame
```

Luego ejecuta:

```
python main.py
```
