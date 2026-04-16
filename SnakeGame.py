import pygame
import sys
import random
from collections import deque

# Constants
ROWS = 20
CELL_SIZE = 30
WIDTH = ROWS * CELL_SIZE
HEIGHT = WIDTH + 40

# Colors
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 155, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Pygame setup
pygame.init()
pygame.mixer.init()
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - BFS")
clock = pygame.time.Clock()
pygame.font.init()
score_font = pygame.font.SysFont("comicsans", 30)

# Load sounds
eat_sound = pygame.mixer.Sound("eat.wav")
gameover_sound = pygame.mixer.Sound("gameover.wav")

# Directions
DIRS = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0)
}

def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(win, BLACK, (x, 40), (x, HEIGHT))
        pygame.draw.line(win, BLACK, (0, x + 40), (WIDTH, x + 40))

def Your_score(score):
    pygame.draw.rect(win, GRAY, (0, 0, WIDTH, 40))
    value = score_font.render("Points: " + str(score), True, BLACK)
    text_rect = value.get_rect(center=(WIDTH // 2, 20))
    win.blit(value, text_rect)

def show_game_over():
    game_over_font = pygame.font.SysFont("comicsansms", 50)
    text = game_over_font.render("GAME OVER", True, RED)
    win.blit(text, [WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2])
    pygame.display.update()
    pygame.time.delay(3000)

def draw(snake, food, score):
    win.fill(WHITE)
    Your_score(score)
    pygame.draw.rect(win, GREEN, (snake[0][0] * CELL_SIZE, snake[0][1] * CELL_SIZE + 40, CELL_SIZE, CELL_SIZE))
    for segment in snake[1:]:
        pygame.draw.rect(win, BLACK, (segment[0] * CELL_SIZE, segment[1] * CELL_SIZE + 40, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(win, RED, (food[0] * CELL_SIZE, food[1] * CELL_SIZE + 40, CELL_SIZE, CELL_SIZE))
    draw_grid() #1
    pygame.display.update()

def random_food(snake):
    while True:
        x = random.randint(0, ROWS - 1)
        y = random.randint(0, ROWS - 1)
        if (x, y) not in snake:
            return (x, y)

def bfs(start, goal, snake_body):
    queue = deque()
    queue.append((start, []))
    visited = set()
    visited.add(start)

    while queue:
        current, path = queue.popleft()
        if current == goal:
            return path

        for direction in ["UP", "DOWN", "LEFT", "RIGHT"]:
            dx, dy = DIRS[direction]
            neighbor = (current[0] + dx, current[1] + dy)

            if (
                0 <= neighbor[0] < ROWS and
                0 <= neighbor[1] < ROWS and
                neighbor not in snake_body and
                neighbor not in visited
            ):
                queue.append((neighbor, path + [direction]))
                visited.add(neighbor)
    return []

def main():
    snake = [(10, 10)]
    food = random_food(snake)
    score = 0

    while True:
        clock.tick(10)
        path = bfs(snake[0], food, snake[1:])
        if not path:
            gameover_sound.play()
            show_game_over()
            pygame.quit()
            sys.exit()

        direction = path[0]
        dx, dy = DIRS[direction]
        new_head = (snake[0][0] + dx, snake[0][1] + dy)

        if new_head in snake or not (0 <= new_head[0] < ROWS and 0 <= new_head[1] < ROWS):
            gameover_sound.play()
            show_game_over()
            pygame.quit()
            sys.exit()

        snake.insert(0, new_head)
        if new_head == food:
            food = random_food(snake)
            score += 1
            eat_sound.play()
        else:
            snake.pop()

        draw(snake, food, score)

main()