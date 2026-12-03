import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL = 20
center_x = (SCREEN_WIDTH//CELL//2) * CELL
center_y = (SCREEN_HEIGHT//CELL//2) * CELL
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
font = pygame.font.SysFont("consolas", 22, bold=True)

# Head of the snake and its base body
head_x = center_x
head_y = center_y
snake = [                   
    (head_x,head_y),
    (center_x - CELL,center_y),
    (center_x - 2*CELL,center_y)
    ]

food_x = random.randint(0,(SCREEN_WIDTH // CELL) -1) * CELL
food_y = random.randint(0,(SCREEN_HEIGHT // CELL) -1) * CELL
food = (food_x,food_y)

clock = pygame.time.Clock()
dx = CELL
dy = 0
score = 0

run = True              # Game Loop
while run:
    screen.fill((18, 18, 28))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                if(dy == CELL):
                    continue
                dy = -CELL
                dx = 0 
            if event.key == pygame.K_s:
                if(dy == -CELL):
                    continue
                dy = CELL
                dx = 0
            if event.key == pygame.K_d:
                if(dx == -CELL):
                    continue
                dx = CELL
                dy = 0
            if event.key == pygame.K_a:
                if(dx == CELL):
                    continue
                dx = -CELL
                dy = 0
    head_x = head_x + dx
    head_y = head_y + dy

    snake.insert(0,(head_x,head_y))

    # Snake out of bounds
    if head_x < 0 or head_x >= SCREEN_WIDTH or head_y < 0 or head_y >= SCREEN_HEIGHT:
        break

    if (head_x,head_y) == food:
        score = score + 1
        while food in snake:
            food_x = random.randint(0,(SCREEN_WIDTH // CELL) -1) * CELL
            food_y = random.randint(0,(SCREEN_HEIGHT // CELL) -1) * CELL
            food = (food_x,food_y)
        
    else:
        snake.pop()
    # Snake eats itself    
    if (head_x, head_y) in snake[1:]:
            break

    for gx in range(0, SCREEN_WIDTH, CELL):
        pygame.draw.line(screen, (28, 28, 42), (gx, 0), (gx, SCREEN_HEIGHT))
    for gy in range(0, SCREEN_HEIGHT, CELL):
        pygame.draw.line(screen, (28, 28, 42), (0, gy), (SCREEN_WIDTH, gy))

    for i, (x, y) in enumerate(snake):
        color = (80, 220, 100) if i == 0 else (45, 175, 75)
        pygame.draw.rect(screen, color, (x+1,y+1,CELL - 2,CELL - 2),border_radius=5)

    pygame.draw.rect(screen,(235, 65, 65),(food[0] + 2,food[1] + 2,CELL - 4,CELL - 4),border_radius=8)
    score_surf = font.render(f"Score: {score}", True, (230, 230, 240))
    screen.blit(score_surf, (12, 10))
    pygame.display.update() 
    clock.tick(10)       

pygame.quit()