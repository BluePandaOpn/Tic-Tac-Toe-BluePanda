# [![INGLISH VERSION](../assets/x100.png)](../README.md)  ES
# **BLUEPANDA ENGINE – Intro Engine v0.1**

Welcome to **BluePanda Engine**, a lightweight and customizable system designed to display **animated intros** for videogames built with **Pygame**.  
This engine provides modern visual effects, smooth animations, and flexible customization options to match any game style.

---

## 🎨 **Light / Dark Mode**
The engine allows you to switch between a **dark** or **light** visual style, making it easy to integrate with the overall aesthetic of your game.

- **Dark mode:** cool tones, ideal for elegant or mysterious intros.  
- **Light mode:** soft and clean colors, perfect for minimalist or kid‑friendly games.

Control it with:

```python
MODO_OSCURO = True  # False for light mode
```

---

## ✨ **Visual Effects**
BluePanda Engine includes several optional effects you can enable or disable depending on your needs:

### 🔹 Glow Effect
Adds a soft halo around the logo, creating a sense of depth and professionalism.

```python
USAR_GLOW = True
```

### 🔹 Shake Effect
Applies a subtle oscillating movement, great for dynamic or action‑oriented intros.

```python
USAR_SHAKE = False
```

### 🔹 Fade In / Fade Out
The logo smoothly appears and fades out at the end of the animation.

```python
USAR_FADE_OUT = True
```

---

## 🔊 **Sound**
The engine can play a sound or music track during the intro.

- Compatible with `.wav`, `.mp3`, and other formats supported by Pygame.
- Enable it with:

```python
USAR_SONIDO = True
```

Place your audio file in the project folder:

```
intro.wav
```

---

## 🎬 **Animations**
The main animation combines:

### ✔ Progressive Zoom  
The logo starts smaller and grows smoothly until reaching its final size.

### ✔ Synchronized Fade‑in  
Opacity increases gradually for a clean and elegant entrance.

### ✔ Automatic Fade‑out  
At the end, the screen darkens to transition into the main menu or game.

### ✔ Adjustable Duration  
You can modify the total animation time:

```python
duracion = 90  # frames
```

---

## 📁 **Recommended Structure**
```
/assets
    logo.png
intro.py
intro.wav (optional)
```

---

## 🚀 **Integrating Into Your Game**
Simply run the script before loading your main menu:

```python
import BluePandaEngine
BluePandaEngine.run()
```