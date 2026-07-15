import random
from dataclasses import dataclass

import pgzrun
from pgzero.actor import Actor
from pgzero.constants import keys
from pgzero.keyboard import keyboard
from pgzero.loaders import sounds

WIDTH = 600
HEIGHT = 400
TITLE = "Catch Ball Game"

CATCHES_PER_PHASE = 5
BASE_BALL_SPEED = 3
BASE_PLAYER_SPEED = 7
BALL_SPEED_PER_PHASE = 0.75
PLAYER_SPEED_PER_PHASE = 1
MAX_PHASE = 10


@dataclass
class GameState:
    score: int = 0
    phase: int = 1
    catches_in_phase: int = 0
    game_over: bool = False
    level_up_timer: float = 0.0
    level_up_text: str = ""


state = GameState()

background = Actor("background", topleft=(0, 0))
player = Actor("player", midbottom=(WIDTH // 2, HEIGHT - 20))
ball = Actor("ball")


def ball_speed() -> float:
    """Velocidade da bolinha conforme a fase atual."""
    return BASE_BALL_SPEED + (state.phase - 1) * BALL_SPEED_PER_PHASE 


def player_speed() -> float:
    """Velocidade do jogador — sobe junto para acompanhar a bolinha."""
    phase_bonus = (state.phase - 1) * PLAYER_SPEED_PER_PHASE
    return BASE_PLAYER_SPEED + phase_bonus


def catches_to_next_phase() -> int:
    """Quantas capturas faltam para a próxima fase."""
    return CATCHES_PER_PHASE - state.catches_in_phase


def reset_ball():
    """Reposiciona a bolinha no topo."""
    ball.pos = random.randint(20, WIDTH - 20), -20


def reset_game():
    """Reinicia placar e fase."""
    state.score = 0
    state.phase = 1
    state.catches_in_phase = 0
    state.game_over = False
    state.level_up_timer = 0.0
    state.level_up_text = ""
    reset_ball()


def advance_phase():
    """Sobe de fase ao completar a meta de capturas."""
    if state.phase >= MAX_PHASE:
        state.catches_in_phase = 0
        return

    state.phase += 1
    state.catches_in_phase = 0
    state.level_up_text = f"Fase {state.phase}!"
    state.level_up_timer = 2.0
    sounds.restart.play()


def on_catch():
    """Registra captura, pontua e verifica avanço de fase."""
    state.score += 1
    state.catches_in_phase += 1
    sounds.catch.play()

    if state.catches_in_phase >= CATCHES_PER_PHASE:
        advance_phase()

    reset_ball()


def draw():
    """Desenha o cenário, atores e placar."""
    background.draw()
    player.draw()
    ball.draw()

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
        f"Próxima fase: {catches_to_next_phase()}",
        midtop=(WIDTH // 2, 10),
        fontsize=22,
        color=(200, 220, 255),
    )

    if state.level_up_timer > 0:
        screen.draw.text(
            state.level_up_text,
            center=(WIDTH // 2, HEIGHT // 2 - 40),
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
    """Atualiza movimento, colisões e timer de level up."""
    if state.game_over:
        return

    if state.level_up_timer > 0:
        state.level_up_timer = max(0.0, state.level_up_timer - dt)

    speed = player_speed()

    if keyboard.left or keyboard.a:
        player.x -= speed
    if keyboard.right or keyboard.d:
        player.x += speed

    player.left = max(0, player.left)
    player.right = min(WIDTH, player.right)

    ball.y += ball_speed()

    if player.colliderect(ball):
        on_catch()
    elif ball.top > HEIGHT:
        state.game_over = True
        sounds.miss.play()


def on_key_down(key):
    """Reinicia o jogo ao pressionar R após game over."""
    if state.game_over and key == keys.R:
        sounds.restart.play()
        reset_game()


reset_ball()
pgzrun.go()
