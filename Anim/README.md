# [![INGLISH VERSION](assets/x100.png)](docs/README.en.md)  EN

# **BLUEPANDA ENGINE – Intro Engine v0.1**

Bienvenido a **BluePanda Engine**, un sistema ligero y personalizable diseñado para mostrar **intros animadas** en videojuegos creados con **Pygame**.  
Este motor ofrece efectos visuales modernos, animaciones suaves y opciones de personalización para adaptarse a cualquier estilo de juego.

---


## 🎨 **Modo Claro / Oscuro**
El motor permite alternar entre un estilo **oscuro** o **claro**, ideal para integrarse con la estética general del juego.

- **Modo oscuro:** tonos fríos, ideal para intros elegantes o misteriosas.  
- **Modo claro:** colores suaves y limpios, perfecto para juegos minimalistas o infantiles.

Se controla mediante la variable:

```python
MODO_OSCURO = True  # False para modo claro
```

---

## ✨ **Efectos Visuales**
BluePanda Engine incluye varios efectos opcionales que puedes activar o desactivar según tus necesidades:

### 🔹 Glow (resplandor)
Añade un halo suave alrededor del logo, generando una sensación de profundidad y profesionalismo.

```python
USAR_GLOW = True
```

### 🔹 Shake (temblor)
Produce un ligero movimiento oscilante, útil para intros dinámicas o juegos de acción.

```python
USAR_SHAKE = False
```

### 🔹 Fade In / Fade Out
El logo aparece suavemente y se desvanece al finalizar la animación.

```python
USAR_FADE_OUT = True
```

---

## 🔊 **Sonido**
El motor permite reproducir un sonido o música durante la intro.

- Compatible con `.wav`, `.mp3` y otros formatos soportados por Pygame.
- Se activa con:

```python
USAR_SONIDO = True
```

Solo necesitas colocar tu archivo en la carpeta del proyecto:

```
intro.wav
```

---

## 🎬 **Animaciones**
La animación principal combina:

### ✔ Zoom progresivo  
El logo inicia más pequeño y crece suavemente hasta alcanzar su tamaño final.

### ✔ Fade-in sincronizado  
La opacidad aumenta gradualmente para una entrada elegante.

### ✔ Fade-out automático  
Al finalizar, la pantalla se oscurece para dar paso al menú principal o al juego.

### ✔ Duración configurable  
Puedes ajustar la duración total modificando:

```python
duracion = 90  # frames
```

---

## 📁 **Estructura recomendada**
```
/assets
    logo.png
intro.py
intro.wav (opcional)
```

---

## 🚀 **Integración en tu juego**
Solo necesitas ejecutar el script antes de cargar tu menú principal:

```python
import BluePandaEngine
BluePandaEngine.run()
```

