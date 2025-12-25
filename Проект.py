import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

# Colors
BLACK = (15, 15, 15)
GREEN = (0, 255, 0)
RED = (255, 50, 50)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()
SPEED = 10

# Fonts
font = pygame.font.SysFont("arial", 25)
game_over_font = pygame.font.SysFont("arial", 50)

# Snake
snake = [(100, 100), (80, 100), (60, 100)]
direction = "RIGHT"

# Food
def spawn_food():
    x = random.randrange(0, WIDTH, CELL_SIZE)
    y = random.randrange(0, HEIGHT, CELL_SIZE)
    return (x, y)

food = spawn_food()

score = 0

def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (0, y), (WIDTH, y))

def draw_snake():
    for block in snake:
        pygame.draw.rect(screen, GREEN, (*block, CELL_SIZE, CELL_SIZE))

def game_over():
    text = game_over_font.render("GAME OVER", True, RED)
    screen.blit(text, (WIDTH // 2 - 140, HEIGHT // 2 - 25))
    pygame.display.flip()
    pygame.time.delay(2000)
    pygame.quit()
    sys.exit()


running = True
while running:
    clock.tick(SPEED)
    screen.fill(BLACK)
    draw_grid()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    # Move snake
    head_x, head_y = snake[0]
    if direction == "UP":
        head_y -= CELL_SIZE
    elif direction == "DOWN":
        head_y += CELL_SIZE
    elif direction == "LEFT":
        head_x -= CELL_SIZE
    elif direction == "RIGHT":
        head_x += CELL_SIZE

    new_head = (head_x, head_y)

    # Collision with wall
    if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
        game_over()

    # Collision with itself
    if new_head in snake:
        game_over()

    snake.insert(0, new_head)

    # Food collision
    if new_head == food:
        score += 5
        food = spawn_food()
    else:
        snake.pop()

    # Draw food
    pygame.draw.rect(screen, RED, (*food, CELL_SIZE, CELL_SIZE))

    # Draw snake
    draw_snake()

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
