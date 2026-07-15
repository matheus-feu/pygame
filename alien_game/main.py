
import pgzrun
from pgzero.actor import Actor
from pgzero.clock import clock
from pgzero.loaders import sounds

alien = Actor('alien')
alien.topright = 0, 10

WIDTH = 500
HEIGHT = alien.height + 20


def draw():
    """
    Desenha cada frame na tela.
    Limpa a tela e desenha o alien na posição atual.
    """
    screen.clear()
    alien.draw()


def update():
    """
    Atualiza a lógica do jogo a cada frame.
    Move o alien para a direita e, ao sair da tela,
    reposiciona-o na borda esquerda para continuar o movimento.
    """
    alien.left += 2
    if alien.left > WIDTH:
        alien.right = 0


def on_mouse_down(pos):
    """Responde ao clique do mouse"""
    if alien.collidepoint(pos):
        sounds.eep.play()
        alien.image = 'alien_hurt'
        clock.schedule_unique(set_alien_normal, 1.0)


def set_alien_hurt():
    """Restaura a imagem padrão do alien após ser atingido."""
    alien.image = 'alien_hurt'
    sounds.eep.play()


def set_alien_normal():
    """Restaura a imagem padrão do alien após ser atingido."""
    alien.image = 'alien'


pgzrun.go()
