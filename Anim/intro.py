import pygame
import sys
import math
import os

# =========================================================
# CONFIGURACIÓN GLOBAL
# =========================================================
MODO_OSCURO = False
USAR_SONIDO = False
USAR_FADE_OUT = True
USAR_SHAKE = False
USAR_GLOW = True

ANCHO, ALTO = 1200, 780

def play_intro():
    pygame.init()
    ventana = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Intro Engine v0.1")

    COLOR_FONDO = (10, 10, 15) if MODO_OSCURO else (245, 245, 245)
    COLOR_TEXTO = (180, 180, 180) if MODO_OSCURO else (80, 80, 80)

    # =========================================================
    # CARGA DE IMAGEN
    # =========================================================
    # Usamos rutas absolutas basadas en la ubicación de este archivo
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Subimos un nivel para encontrar la carpeta assets en la raíz del proyecto
    root_dir = os.path.dirname(base_dir)
    img_path = os.path.join(base_dir, "assets", "logo.png")
    imagen_original = pygame.image.load(img_path).convert_alpha()

    max_ancho, max_alto = int(ANCHO * 0.7), int(ALTO * 0.7)
    ancho_img, alto_img = imagen_original.get_size()
    factor = min(max_ancho / ancho_img, max_alto / alto_img)

    nuevo_ancho, nuevo_alto = int(ancho_img * factor), int(alto_img * factor)
    imagen_original = pygame.transform.smoothscale(imagen_original, (nuevo_ancho, nuevo_alto))

    x_centro = (ANCHO - nuevo_ancho) // 2
    y_centro = (ALTO - nuevo_alto) // 2

    # =========================================================
    # TEXTO
    # =========================================================
    fuente = pygame.font.SysFont("Arial", 26)
    texto = fuente.render("V0.1", True, COLOR_TEXTO)
    texto_rect = texto.get_rect(bottomright=(ANCHO - 20, ALTO - 20))

    # =========================================================
    # SONIDO (opcional)
    # =========================================================
    if USAR_SONIDO:
        sound_path = os.path.join(base_dir, "intro.wav")
        pygame.mixer.music.load(sound_path)
        pygame.mixer.music.play()

    # =========================================================
    # ANIMACIÓN
    # =========================================================
    clock = pygame.time.Clock()
    duracion = 90
    frame = 0
    zoom_inicial = 0.70

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

        ventana.fill(COLOR_FONDO)

        # ------------------------------
        # FADE IN + ZOOM
        # ------------------------------
        t = min(frame / duracion, 1)
        alpha = int(255 * t)
        escala = zoom_inicial + (1 - zoom_inicial) * t

        ancho_anim = int(nuevo_ancho * escala)
        alto_anim = int(nuevo_alto * escala)
        imagen_anim = pygame.transform.smoothscale(imagen_original, (ancho_anim, alto_anim))
        imagen_anim.set_alpha(alpha)

        x_anim = (ANCHO - ancho_anim) // 2
        y_anim = (ALTO - alto_anim) // 2

        # ------------------------------
        # EFECTO GLOW (suave)
        # ------------------------------
        if USAR_GLOW:
            glow = pygame.transform.smoothscale(imagen_anim, (ancho_anim + 20, alto_anim + 20))
            glow.set_alpha(int(alpha * 0.3))
            ventana.blit(glow, (x_anim - 10, y_anim - 10))

        # ------------------------------
        # EFECTO SHAKE (temblor)
        # ------------------------------
        if USAR_SHAKE:
            shake_x = int(math.sin(frame * 0.4) * 4)
            shake_y = int(math.cos(frame * 0.4) * 4)
            ventana.blit(imagen_anim, (x_anim + shake_x, y_anim + shake_y))
        else:
            ventana.blit(imagen_anim, (x_anim, y_anim))

        # ------------------------------
        # FADE OUT final
        # ------------------------------
        if USAR_FADE_OUT and frame > duracion:
            fade_t = (frame - duracion) / 40
            fade_t = min(fade_t, 1)
            overlay = pygame.Surface((ANCHO, ALTO))
            overlay.fill(COLOR_FONDO)
            overlay.set_alpha(int(fade_t * 255))
            ventana.blit(overlay, (0, 0))

            if fade_t >= 1:
                running = False

        ventana.blit(texto, texto_rect)

        pygame.display.flip()
        clock.tick(60)
        frame += 1

if __name__ == "__main__":
    play_intro()
    pygame.quit()
    sys.exit()
