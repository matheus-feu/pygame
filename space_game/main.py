import random
from dataclasses import dataclass, field

import pgzrun
from pgzero.actor import Actor
from pgzero.constants import keys
from pgzero.keyboard import keyboard
from pgzero.loaders import sounds

# Dimensões da tela
WIDTH = 600
HEIGHT = 600
TITLE = "Space Game"

# Constantes do jogo
KILLS_PER_PHASE = 8
BASE_ENEMY_SPEED = 2
ENEMY_SPEED_PER_PHASE = 0.6
BASE_SPAWN_INTERVAL = 1.4
SPAWN_INTERVAL_PER_PHASE = 0.08
MIN_SPAWN_INTERVAL = 0.45
BULLET_SPEED = 10
SHIP_SPEED = 5
SHOOT_COOLDOWN = 0.25
MAX_PHASE = 10


@dataclass
class GameState:
    """Estado do jogo"""

    score: int = 0 # Pontuação total
    phase: int = 1 # Fase atual
    kills_in_phase: int = 0 # Quantidade de inimigos mortos na fase atual
    game_over: bool = False # Variável para verificar se o jogo está sobre
    level_up_timer: float = 0.0 # Timer para o texto de level up
    level_up_text: str = "" # Texto de level up
    shoot_timer: float = 0.0 # Timer para o cooldown do tiro
    spawn_timer: float = 0.0 # Timer para o spawn dos inimigos
    bullets: list = field(default_factory=list) # Lista de tiros
    enemies: list = field(default_factory=list) # Lista de inimigos


state = GameState()

background = Actor("background", topleft=(0, 0))
background_copy = Actor("background", topleft=(0, -HEIGHT))
ship = Actor("ship", center=(WIDTH // 2, HEIGHT - 80))


def enemy_speed() -> float:
    """Velocidade dos asteroides conforme a fase."""
    return BASE_ENEMY_SPEED + (state.phase - 1) * ENEMY_SPEED_PER_PHASE


def spawn_interval() -> float:
    """Intervalo entre spawns — diminui a cada fase."""
    interval = BASE_SPAWN_INTERVAL - (state.phase - 1) * SPAWN_INTERVAL_PER_PHASE
    return max(MIN_SPAWN_INTERVAL, interval)


def scroll_speed() -> float:
    """Sensação de subida — o fundo desce."""
    return 1.0 + (state.phase - 1) * 0.15 # Velocidade de rolagem do fundo


def reset_game():
    """Reinicia partida."""
    state.score = 0 # Reseta a pontuação
    state.phase = 1 # Reseta a fase atual
    state.kills_in_phase = 0 # Reseta a quantidade de inimigos mortos na fase atual
    state.game_over = False # Reseta a variável de game over
    state.level_up_timer = 0.0 # Reseta o timer de level up
    state.level_up_text = "" # Reseta o texto de level up
    state.shoot_timer = 0.0 # Reseta o timer de cooldown do tiro
    state.spawn_timer = 0.0 # Reseta o timer de spawn dos inimigos
    state.bullets.clear() # Limpa a lista de tiros
    state.enemies.clear() # Limpa a lista de inimigos
    ship.center = (WIDTH // 2, HEIGHT - 80) # Centraliza a nave
    background.topleft = (0, 0) # Reseta o fundo
    background_copy.topleft = (0, -HEIGHT) # Reseta o fundo copiado


def advance_phase():
    """Sobe de fase ao destruir asteroides suficientes."""
    if state.phase >= MAX_PHASE:
        state.kills_in_phase = 0
        return

    state.phase += 1 # Avança para a próxima fase
    state.kills_in_phase = 0 # Reseta a quantidade de inimigos mortos na fase atual
    state.level_up_text = f"Fase {state.phase}!" # Texto de level up
    state.level_up_timer = 2.0 # Reseta o timer de level up
    sounds.level_up.play() # Toca o som de level up


def spawn_enemy():
    """Cria um asteroide no topo da tela."""
    x = random.randint(30, WIDTH - 30)
    state.enemies.append(Actor("enemy", pos=(x, -20)))


def shoot():
    """Dispara um laser a partir da nave."""
    if state.shoot_timer > 0:
        return

    bullet = Actor("bullet", midbottom=ship.midtop) # Cria um tiro a partir da nave
    state.bullets.append(bullet) # Adiciona o tiro à lista de tiros
    state.shoot_timer = SHOOT_COOLDOWN # Reseta o timer de cooldown do tiro
    sounds.shoot.play() # Toca o som de tiro


def on_enemy_destroyed():
    """Pontua e verifica avanço de fase."""
    state.score += 1 # Incrementa a pontuação
    state.kills_in_phase += 1 # Incrementa a quantidade de inimigos mortos na fase atual
    sounds.hit.play() # Toca o som de tiro

    if state.kills_in_phase >= KILLS_PER_PHASE:
        advance_phase() # Avança para a próxima fase


def scroll_background():
    """Rola o fundo para dar sensação de subida."""
    speed = scroll_speed()
    background.y += speed # Rola o fundo para dar sensação de subida
    background_copy.y += speed # Rola o fundo copiado para dar sensação de subida

    if background.top >= HEIGHT:
        background.top = background_copy.top - HEIGHT # Reseta o fundo  
    if background_copy.top >= HEIGHT:
        background_copy.top = background.top - HEIGHT # Reseta o fundo copiado


def draw():
    """Desenha cenário, nave, tiros e inimigos."""
    background.draw()
    background_copy.draw()

    for bullet in state.bullets:
        bullet.draw()
    for enemy in state.enemies:
        enemy.draw()
    ship.draw()

    screen.draw.text(
        f"Score: {state.score}",
        topleft=(10, 10),
        fontsize=32,
        color="white",
    )
    screen.draw.text(
        f"Fase {state.phase}",
        topright=(WIDTH - 10, 10),
        fontsize=28,
        color="white",
    )
    screen.draw.text(
        f"Próxima fase: {KILLS_PER_PHASE - state.kills_in_phase}",
        midtop=(WIDTH // 2, 10),
        fontsize=22,
        color=(200, 220, 255),
    )

    if state.level_up_timer > 0:
        screen.draw.text(
            state.level_up_text,
            center=(WIDTH // 2, HEIGHT // 2 - 50),
            fontsize=48,
            color=(255, 230, 100),
        )

    if state.game_over:
        screen.draw.text(
            f"Game Over - Fase {state.phase} - pressione R",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=32,
            color="white",
        )


def update(dt):
    """Atualiza movimento, tiros, inimigos e colisões."""
    if state.game_over:
        return

    if state.level_up_timer > 0:
        state.level_up_timer = max(0.0, state.level_up_timer - dt)

    if state.shoot_timer > 0:
        state.shoot_timer = max(0.0, state.shoot_timer - dt)

    if keyboard.space:
        shoot()

    if keyboard.left or keyboard.a:
        ship.x -= SHIP_SPEED
    if keyboard.right or keyboard.d:
        ship.x += SHIP_SPEED
    if keyboard.up or keyboard.w:
        ship.y -= SHIP_SPEED
    if keyboard.down or keyboard.s:
        ship.y += SHIP_SPEED

    ship.left = max(0, ship.left)
    ship.right = min(WIDTH, ship.right)
    ship.top = max(HEIGHT // 2, ship.top)
    ship.bottom = min(HEIGHT - 10, ship.bottom)

    scroll_background()

    state.spawn_timer -= dt
    if state.spawn_timer <= 0:
        spawn_enemy()
        state.spawn_timer = spawn_interval()

    speed = enemy_speed()

    for bullet in state.bullets[:]:
        bullet.y -= BULLET_SPEED
        if bullet.bottom < 0:
            state.bullets.remove(bullet)

    for enemy in state.enemies[:]:
        enemy.y += speed

        if enemy.colliderect(ship):
            state.game_over = True
            sounds.explosion.play()
            return

        if enemy.top > HEIGHT:
            state.enemies.remove(enemy)
            continue

        for bullet in state.bullets[:]:
            if bullet.colliderect(enemy):
                state.bullets.remove(bullet)
                state.enemies.remove(enemy)
                on_enemy_destroyed()
                break


def on_key_down(key):
    """Reinicia com R após game over."""
    if state.game_over and key == keys.R:
        sounds.level_up.play()
        reset_game()


pgzrun.go()
