
import os

ASSETS_DIR = "assets"
DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "na_selva.db")
TOP_N = 3

MENU_WIDTH = 900
MENU_HEIGHT = 500

FPS = 60

COLOR_TEXT = (255, 255, 255)
COLOR_SELECTED = (255, 220, 0)

FONT_SIZE_MENU = 44
FONT_SIZE_SCORE = 34
FONT_SIZE_HUD = 22

GRAVITY = 1200.0
JUMP_SPEED = 500.0
JUMP_STOMP_BOUNCE = 520.0
PLAYER_SPEED = 300.0
PLAYER_SCALE = 1.0

WORLD_SPEED = 250.0

LAYER_SPEEDS = {
    "Layer_1": 0.00,
    "Layer_2": 0.05,
    "Layer_3": 0.10,
    "Layer_4": 0.20,
    "Layer_5": 0.35,
    "Layer_6": 0.50,
    "Layer_7": 0.75,
    "Layer_8": 1.00,
}











##
# =========================
# BOAR (JAVALI)
# =========================

# Arquivos dos spritesheets
BOAR_RUN_SPRITESHEET = "Boar_Run.png"
BOAR_ATTACK_SPRITESHEET = "Boar_Attack.png"
BOAR_DEAD_SPRITESHEET = "Boar_Death.png"

# =========================
# BOAR - SPAWN VARIÁVEL E PROGRESSIVO
# =========================

# Intervalo inicial de spawn (segundos)
BOAR_SPAWN_MIN_START = 1.2   # mínimo no início
BOAR_SPAWN_MAX_START = 2.5   # máximo no início

# Intervalo mínimo possível (limite da dificuldade)
BOAR_SPAWN_MIN_LIMIT = 1.8
BOAR_SPAWN_MAX_LIMIT = 5

# A cada X segundos, o spawn fica mais rápido
BOAR_SPAWN_DECREASE_EVERY = 10.0  # segundos

# Quanto diminui por etapa
BOAR_SPAWN_STEP = 0.15

# =========================
# BOAR - DIFICULDADE PROGRESSIVA
# =========================

# A cada X segundos, a velocidade aumenta um pouco
BOAR_SPEED_INCREASE_EVERY = 6.0   # segundos

# Quanto aumenta por etapa
BOAR_SPEED_STEP = 0.12             # 8% mais rápido a cada etapa

# Limite máximo de velocidade (multiplicador)
BOAR_SPEED_MAX_MULT = 100          # no máximo 2x a velocidade base
# -------------------------
# GRADE DO SPRITESHEET
# -------------------------
# Sua imagem tem:
# 5 colunas (frames por animação)
# 4 linhas (tipos de animação)

BOAR_SPRITE_COLS = 5      # <- NÃO mudar (confirmado pela imagem)
BOAR_SPRITE_ROWS = 4     # <- NÃO mudar (confirmado pela imagem)

# Qual linha usar (começa do zero):
# 0 = idle
# 1 = correr  ✅
# 2 = ataque
# 3 = morte
BOAR_ROW = 2              # <- ESTA É A LINHA DO RUN

# --- DEATH (morte) ---
BOAR_DEAD_COLS = 4
BOAR_DEAD_ROWS = 4
BOAR_DEAD_ROW = 2       # 3ª linha (começa do zero)

# -------------------------
# TAMANHO DO BOAR
# -------------------------
# 1.0 = tamanho original
# Se ficar pequeno, teste 1.2 ou 1.4
BOAR_SCALE = 1.5          # <- MUDE AQUI SE PRECISAR

# -------------------------
# COLISÃO
# -------------------------
# Quanto maior, menor a área de colisão
BOAR_HITBOX_SHRINK = 6    # <- AJUSTE FINO DE COLISÃO

# -------------------------
# TEMPOS (pode deixar)
# -------------------------
BOAR_ATTACK_TIME = 0.35
BOAR_DEAD_TIME = 0.0

# -------------------------
# SPAWN E VELOCIDADE
# -------------------------
BOAR_SPAWN_PER_SEC = 0.60
BOAR_SPEED_FACTOR = 0.4
##
#BOAR_ATTACK_SPRITESHEET = "Boar_Attack.png"
#BOAR_DEAD_SPRITESHEET = "Boar_Death.png"
#BOAR_SPRITE_COLS = 6
#BOAR_SPRITE_ROWS = 4
#BOAR_ROW = 2
#BOAR_SCALE = 1.0
#BOAR_HITBOX_SHRINK = 6
#BOAR_ATTACK_TIME = 0.35
##BOAR_DEAD_TIME = 0.60
#BOAR_SPAWN_PER_SEC = 0.60
#BOAR_SPEED_FACTOR = 0.4


# =========================
# BIRD (FIXO)
# =========================
BIRD_FLY_SPRITESHEET = "Bird_Fly.png"  # <- mantém esse nome

BIRD_SCALE = 0.1
BIRD_HITBOX_SHRINK = 10
BIRD_SPEED_FACTOR = 0.8

# Spawn fixo
BIRD_SPAWN_SECONDS = 5.0

# Altura fixa (sem variar no Y)
BIRD_Y_FIXED = 80   # <- MUDE AQUI para subir/descer o pássaro

# (Opcional) spawn com offset no X (varia só o ponto de entrada)
BIRD_SPAWN_X_MIN = 220
BIRD_SPAWN_X_MAX = 220


# Spawn do pássaro (em segundos)
BIRD_SPAWN_MIN = 5.0
BIRD_SPAWN_MAX = 10.0


PLAYER_SPRITESHEET = "player.png"
PLAYER_SPRITE_COLS = 1
PLAYER_SPRITE_ROWS = 1
PLAYER_WALK_ROW = 0
PLAYER_IDLE_INDEX = 0
PLAYER_ANIM_FPS = 0

