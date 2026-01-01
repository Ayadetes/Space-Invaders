import math
import random
import pygame

screen_width = 800
screen_height = 500
player_start_x = 370
player_start_y = 380
Enemy_start_min_y = 50
Enemy_start_max_y = 150
Enemy_speed_x = 1
Enemy_speed_y = 1
Bullet_speed_y = 10
collision_distance = 27

pygame.init()


screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invaders")
screen = pygame.display.set_mode((800, 600))
background = pygame.image.load("MarioBG.png")
icon = pygame.image.load("Spaceship.png")
pygame.display.set_icon(icon)
playerImg = pygame.image.load("Spaceship.png")
playerX = player_start_x
playerY = player_start_y
playerX_change = 0

enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("Enemy.png"))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(Enemy_start_min_y, Enemy_start_max_y))
    enemyX_change.append(Enemy_speed_x)
    enemyY_change.append(Enemy_speed_y)

bulletImg = pygame.image.load("Bullet.png")
bulletx = 0
bullety = playerY
bulletx_change = 0
bullety_change = Bullet_speed_y
bulletfire = "ready"

score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
textX = 10
textY = 10

over_font = pygame.font.Font("freesansbold.ttf", 64)

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bulletfire
    bulletfire = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletx, bullety):
    distance = math.sqrt((enemyX - bulletx) ** 2 + (enemyY - bullety) ** 2)
    return distance < collision_distance

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_SPACE:
                if bulletfire == "ready":
                    bulletx = playerX
                    fire_bullet(bulletx, bullety)

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    playerX += playerX_change
    playerX = max(0, min(playerX, 736))

    for i in range(num_of_enemies):
        if enemyY[i] > 340:
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = Enemy_speed_x
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -Enemy_speed_x
            enemyY[i] += enemyY_change[i]

        collision = isCollision(enemyX[i], enemyY[i], bulletx, bullety)
        if collision:
            bullety = playerY
            bulletfire = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(Enemy_start_min_y, Enemy_start_max_y)

        enemy(enemyX[i], enemyY[i], i)

    if bullety <= 0:
        bullety = playerY
        bulletfire = "ready"
    elif bulletfire == "fire":
        fire_bullet(bulletx, bullety)
        bullety -= bullety_change

    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.flip()

        