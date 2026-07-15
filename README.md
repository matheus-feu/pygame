# Pygame Zero — Coleção de Jogos

Coleção de jogos 2D feitos com [Pygame Zero](https://pygame-zero.readthedocs.io/) (pgzero), uma biblioteca Python para criar games de forma simples.

## Jogos incluídos

| Jogo | Pasta | Descrição |
|------|-------|-----------|
| **Space Game** | `space_game/` | Nave espacial que dispara lasers e destrói asteroides em fases progressivas |
| **Catch Ball Game** | `catch_game/` | Pegue bolinhas que caem do topo da tela antes que escapem |
| **Alien Game** | `alien_game/` | Clique no alien que se move pela tela |

## Requisitos

- Python 3.8+
- Dependências listadas em `requirements.txt`

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/matheus-feu/pygame.git
cd pygame
```

2. (Recomendado) Crie e ative um ambiente virtual:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como jogar

Entre na pasta do jogo desejado e execute com `pgzrun`:

```bash
cd space_game
pgzrun main.py
```

Substitua `space_game` por `catch_game` ou `alien_game` para os outros jogos.

---

### Space Game

Destrua asteroides, acumule pontos e avance de fase. A dificuldade aumenta a cada fase (inimigos mais rápidos e spawns mais frequentes).

**Controles:**

| Tecla | Ação |
|-------|------|
| `←` / `A` | Mover para a esquerda |
| `→` / `D` | Mover para a direita |
| `↑` / `W` | Mover para cima |
| `↓` / `S` | Mover para baixo |
| `Espaço` | Atirar |
| `R` | Reiniciar (após Game Over) |

**Objetivo:** destruir 8 asteroides por fase para avançar (até a fase 10). Evite colidir com os inimigos.

---

### Catch Ball Game

Mova o jogador na parte inferior da tela e capture as bolinhas que caem. A velocidade aumenta a cada fase.

**Controles:**

| Tecla | Ação |
|-------|------|
| `←` / `A` | Mover para a esquerda |
| `→` / `D` | Mover para a direita |
| `R` | Reiniciar (após Game Over) |

**Objetivo:** capturar 5 bolinhas por fase para avançar (até a fase 10). Se a bolinha cair fora da tela, é Game Over.

---

### Alien Game

Um alien se move da esquerda para a direita na tela. Clique nele para ouvir um som e ver a animação de dano.

**Controles:**

| Ação | Descrição |
|------|-----------|
| Clique do mouse | Clicar no alien |

---

## Estrutura do projeto

```
pygame/
├── requirements.txt
├── space_game/
│   ├── main.py
│   ├── images/
│   └── sounds/
├── catch_game/
│   ├── main.py
│   ├── images/
│   └── sounds/
└── alien_game/
    ├── main.py
    ├── images/
    └── sounds/
```

Cada jogo segue a convenção do Pygame Zero: imagens em `images/` e sons em `sounds/`, carregados automaticamente pelo nome do arquivo.

## Tecnologias

- [Pygame Zero](https://pygame-zero.readthedocs.io/) — framework de jogos
- [Pygame](https://www.pygame.org/) — biblioteca gráfica
- Python 3

## Licença

Projeto de estudo/portfólio. Sinta-se livre para usar e modificar.
