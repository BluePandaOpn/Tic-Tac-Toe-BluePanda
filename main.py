import pygame
import sys
import os
import random
#import Anim
import json
from bluepanda import BluePanda

# --- CONFIGURACIÓN ---
WIDTH, HEIGHT = 1200, 780
FPS = 60
BG_LIGHT = (250, 252, 255)
TEXT_DARK = (40, 45, 50)
COLOR_ORO = (255, 210, 0)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tic Tac Toe - Ultimate Edition")
        self.clock = pygame.time.Clock()
        
        self.state = "MENU" 
        self.lives = 3
        self.streak = 0
        self.coins = 200
        
        # --- SISTEMA DE GUARDADO ---
        self.save_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "savegame.json")
        self.autosave_interval = 30000  # Guardar cada 30 segundos
        self.last_save_time = pygame.time.get_ticks()

        self.assets = {}
        self.load_all_assets()
        
        # Fuentes
        self.font_big = pygame.font.SysFont("Verdana", 90, bold=True)
        self.font_mid = pygame.font.SysFont("Verdana", 35, bold=True)
        self.font_small = pygame.font.SysFont("Verdana", 22, bold=True)
        
        self.load_game()
        self.reset_match()

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def load_all_assets(self):
        # Usamos la ruta absoluta del archivo para evitar errores si se ejecuta desde otra carpeta
        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, "assets")
        
        # Definimos tamaños específicos para que tus botones se vean bien
        scales = {
            "items/Tablero.png": (550, 550),
            "items/X.png": (130, 130),
            "items/O.png": (130, 130),
            "items/Corazon.png": (45, 45),
            "items/moneda.png": (35, 35),
            "Buttons/play.png": (250, 100),
            "Buttons/shop.png": (250, 100),
            "Buttons/salir.png": (250, 100)
        }

        for name, size in scales.items():
            # Normalizamos la ruta para asegurar compatibilidad en GitHub/Linux/Windows
            safe_name = name.replace("/", os.sep)
            full_path = os.path.join(path, safe_name)
            
            if os.path.exists(full_path):
                img = pygame.image.load(full_path).convert_alpha()
                # Extraemos solo el nombre del archivo sin extensión ni ruta (ej: "Buttons/play.png" -> "play")
                key = os.path.splitext(os.path.basename(safe_name))[0]
                self.assets[key] = pygame.transform.smoothscale(img, size)
            else:
                # Si no encuentra la moneda.png, crea un círculo amarillo temporal
                if "moneda.png" in name:
                    surf = pygame.Surface(size, pygame.SRCALPHA)
                    pygame.draw.circle(surf, COLOR_ORO, (size[0]//2, size[1]//2), size[0]//2)
                    self.assets["moneda"] = surf
                print(f"Advertencia: No se encontró {full_path}")
        
        # --- SISTEMA DE SONIDO ---
        self.sounds = {}
        
        # Música de fondo
        music_path = os.path.join(path, "music", "Fondo.wav")
        if os.path.exists(music_path):
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1) # Loop infinito
            pygame.mixer.music.set_volume(0.3)
            
        # Efectos
        sfx = {
            "click": os.path.join("sounds", "Clic.wav"),   # Botones y poner ficha
            "error": os.path.join("sounds", "Error.wav"),   # Movimiento inválido
            "dinero": os.path.join("sounds", "Dinero.wav")  # Ganar
        }
        
        for name, file in sfx.items():
            fpath = os.path.join(path, file)
            if os.path.exists(fpath):
                self.sounds[name] = pygame.mixer.Sound(fpath)

    def save_game(self):
        """Guarda vidas, monedas y racha en un JSON."""
        data = {
            "lives": self.lives,
            "coins": self.coins,
            "streak": self.streak
        }
        try:
            with open(self.save_file, "w") as f:
                json.dump(data, f)
            print("Juego guardado correctamente.")
        except Exception as e:
            print(f"Error al guardar: {e}")

    def load_game(self):
        """Carga los datos guardados si existen."""
        if os.path.exists(self.save_file):
            try:
                with open(self.save_file, "r") as f:
                    data = json.load(f)
                    self.lives = data.get("lives", 3)
                    self.coins = data.get("coins", 200)
                    self.streak = data.get("streak", 0)
            except Exception as e:
                print(f"Error al cargar: {e}")

    def reset_match(self):
        self.board = [[None]*3 for _ in range(3)]
        self.turn = "X" # Siempre empieza el jugador
        self.game_over = False
        self.winner = None

    def draw_button(self, key, center_pos):
        img = self.assets[key]
        rect = img.get_rect(center=center_pos)
        mouse = pygame.mouse.get_pos()
        
        # Efecto de escala al pasar el mouse
        if rect.collidepoint(mouse):
            scaled_size = (int(rect.width * 1.05), int(rect.height * 1.05))
            scaled_img = pygame.transform.smoothscale(img, scaled_size)
            self.screen.blit(scaled_img, scaled_img.get_rect(center=center_pos))
        else:
            self.screen.blit(img, rect)
        return rect

    def draw_menu(self):
        self.screen.fill(BG_LIGHT)
        title = self.font_big.render("3 EN RAYA", True, TEXT_DARK)
        self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))
        
        self.btn_play = self.draw_button("play", (WIDTH//2, 380))
        self.btn_shop = self.draw_button("shop", (WIDTH//2, 500))
        self.btn_exit = self.draw_button("salir", (WIDTH//2, 620))

    def draw_shop(self):
        self.screen.fill(BG_LIGHT)
        title = self.font_mid.render("TIENDA", True, TEXT_DARK)
        self.screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))
        
        # Balance con logo moneda.png
        self.screen.blit(self.assets["moneda"], (WIDTH//2 - 60, 150))
        bal_txt = self.font_mid.render(f"{self.coins}", True, TEXT_DARK)
        self.screen.blit(bal_txt, (WIDTH//2 - 10, 145))

        # Item Vida
        pygame.draw.rect(self.screen, (240, 240, 240), (WIDTH//2 - 200, 250, 400, 200), border_radius=20)
        self.screen.blit(self.assets["Corazon"], (WIDTH//2 - 22, 280))
        desc = self.font_small.render("1 VIDA EXTRA (100¢)", True, TEXT_DARK)
        self.screen.blit(desc, (WIDTH//2 - desc.get_width()//2, 340))
        self.btn_buy_life = self.draw_button("play", (WIDTH//2, 400)) # Usar play como botón de aceptar

        self.btn_back = self.draw_button("salir", (WIDTH//2, 650))

    def draw_playing(self):
        self.screen.fill(BG_LIGHT)
        
        # HUD: Vidas y Monedas
        for i in range(3):
            alpha = 255 if i < self.lives else 50
            h = self.assets["Corazon"].copy()
            h.set_alpha(alpha)
            self.screen.blit(h, (50 + (i*55), 35))
            
        self.screen.blit(self.assets["moneda"], (WIDTH - 200, 40))
        coin_txt = self.font_mid.render(f"{self.coins}", True, TEXT_DARK)
        self.screen.blit(coin_txt, (WIDTH - 150, 35))
        
        # Tablero
        board_rect = self.assets["Tablero"].get_rect(center=(WIDTH//2, HEIGHT//2 + 40))
        self.screen.blit(self.assets["Tablero"], board_rect)
        
        # Dibujar X y O
        s_x, s_y = board_rect.topleft
        cell = 550 // 3
        for r in range(3):
            for c in range(3):
                if self.board[r][c]:
                    img = self.assets["X"] if self.board[r][c] == "X" else self.assets["O"]
                    rect = img.get_rect(center=(s_x + c*cell + cell//2, s_y + r*cell + cell//2))
                    self.screen.blit(img, rect)

        if self.game_over:
            msg = "¡GANASTE!" if self.winner == "X" else ("¡PERDISTE!" if self.winner == "O" else "EMPATE")
            txt = self.font_mid.render(msg, True, (0, 150, 0) if self.winner == "X" else (200, 0, 0))
            self.screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT - 70))

    def machine_move(self):
        """IA avanzada con dificultad dinámica."""
        if self.game_over:
            return

        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] is None]
        if not empty_cells:
            return

        # --- DIFICULTAD DINÁMICA ---
        # A más racha, más difícil la IA
        if self.streak >= 5:
            difficulty = 3   # Ultra buena
        elif self.streak >= 2:
            difficulty = 2   # Media
        else:
            difficulty = 1   # Débil

        # --- IA SEGÚN DIFICULTAD ---
        move = None
        if difficulty == 3:
            # IA perfecta
            move = self.best_move_minimax()
        elif difficulty == 2:
            # 70% minimax, 30% aleatorio
            if random.random() < 0.7:
                move = self.best_move_minimax()
            else:
                move = random.choice(empty_cells)
        else:  # difficulty == 1
            # IA débil: 30% minimax, 70% aleatorio
            if random.random() < 0.3:
                move = self.best_move_minimax()
            else:
                move = random.choice(empty_cells)

        # --- Realizar movimiento ---
        if move:
            r, c = move
            self.board[r][c] = "O"
            res = self.get_winner()
            if res:
                self.game_over, self.winner = True, res
                if res == "O":
                    self.lives -= 1
                    self.streak = 0
            else:
                self.turn = "X"

    def best_move_minimax(self):
        best_score = -float('inf')
        move = None
        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "O"
                    score = self.minimax(False)
                    self.board[r][c] = None
                    if score > best_score:
                        best_score = score
                        move = (r, c)
        return move

    def minimax(self, is_maximizing):
        winner = self.get_winner()
        if winner == "O": return 1
        if winner == "X": return -1
        if winner == "Draw": return 0

        best_score = -float('inf') if is_maximizing else float('inf')
        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "O" if is_maximizing else "X"
                    score = self.minimax(not is_maximizing)
                    self.board[r][c] = None
                    if is_maximizing:
                        best_score = max(score, best_score)
                    else:
                        best_score = min(score, best_score)
        return best_score

    def get_winner(self):
        b = self.board
        for i in range(3):
            if b[i][0] == b[i][1] == b[i][2] and b[i][0]: return b[i][0]
            if b[0][i] == b[1][i] == b[2][i] and b[0][i]: return b[0][i]
        if b[0][0] == b[1][1] == b[2][2] and b[0][0]: return b[0][0]
        if b[0][2] == b[1][1] == b[2][0] and b[0][2]: return b[0][2]
        if all(all(row) for row in b): return "Draw"
        return None

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.state = "MENU"
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                if self.state == "MENU":
                    if self.btn_play.collidepoint(pos): 
                        self.play_sound("click")
                        self.state = "PLAYING"; self.reset_match()
                    if self.btn_shop.collidepoint(pos): 
                        self.play_sound("click")
                        self.state = "SHOP"
                    if self.btn_exit.collidepoint(pos): pygame.quit(); sys.exit()
                
                elif self.state == "SHOP":
                    if self.btn_back.collidepoint(pos): 
                        self.play_sound("click")
                        self.state = "MENU"
                    if self.btn_buy_life.collidepoint(pos) and self.coins >= 100 and self.lives < 3:
                        self.play_sound("click")
                        self.coins -= 100; self.lives += 1
                
                elif self.state == "PLAYING":
                    if self.game_over:
                        if self.lives > 0: self.reset_match()
                        else: self.state = "SHOP"
                    elif self.turn == "X":
                        rect = self.assets["Tablero"].get_rect(center=(WIDTH//2, HEIGHT//2 + 40))
                        if rect.collidepoint(pos):
                            c, r = (pos[0]-rect.x)//(550//3), (pos[1]-rect.y)//(550//3)
                            if 0 <= r < 3 and 0 <= c < 3:
                                if self.board[int(r)][int(c)] is None:
                                    self.play_sound("click")
                                    self.board[int(r)][int(c)] = "X"
                                    res = self.get_winner()
                                    if res:
                                        self.game_over, self.winner = True, res
                                        if res == "X": 
                                            self.play_sound("dinero")
                                            self.streak += 1; self.coins += 50
                                    else:
                                        self.turn = "O"
                                        pygame.time.set_timer(pygame.USEREVENT, 600) # Delay para la IA
                                else:
                                    self.play_sound("error")

            if event.type == pygame.USEREVENT and self.state == "PLAYING" and self.turn == "O":
                self.machine_move()
                pygame.time.set_timer(pygame.USEREVENT, 0)

    def run(self):
        try:
            while True:
                self.handle_events()
                
                # Autosave
                now = pygame.time.get_ticks()
                if now - self.last_save_time > self.autosave_interval:
                    self.save_game()
                    self.last_save_time = now

                if self.state == "MENU": self.draw_menu()
                elif self.state == "PLAYING": self.draw_playing()
                elif self.state == "SHOP": self.draw_shop()
                pygame.display.flip()
                self.clock.tick(FPS)
        except Exception as e:
            print(f"Cierre inesperado: {e}")
        finally:
            self.save_game()
            if pygame.get_init():
                pygame.quit()

if __name__ == "__main__":
    BluePanda()
    Game().run()