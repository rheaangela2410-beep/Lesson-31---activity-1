import math
import random
import pygame

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader")

# Load images
background = pygame.image.load("background.png")
playerImg = pygame.image.load("player.png")
enemyImg = pygame.image.load("enemy.png")
bulletImg = pygame.image.load("bullet.png")

# Player settings
playerX = 370
playerY = 380
playerSpeed = 5

# Enemy settings
num_of_enemies = 7

enemyX = []
enemyY = []
enemySpeedX = []
enemySpeedY = []

for i in range(num_of_enemies):
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 150))
    enemySpeedX.append(4)
    enemySpeedY.append(40)

# Bullet settings
bulletX = 0
bulletY = 380
bulletSpeedY = 10
bulletState = "ready"

# Score, level and lives
score = 0
level = 1
lives = 3

font = pygame.font.Font(None, 36)

# Game over function
def game_over_text():
    game_over = font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(game_over, (300, 250))

# Score function
def show_score():
    score_text = font.render("Score : " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

# Lives function
def show_lives():
    lives_text = font.render("Lives : " + str(lives), True, (255, 255, 255))
    screen.blit(lives_text, (350, 10))

# Player function
def player(x, y):
    screen.blit(playerImg, (x, y))

# Enemy function
def enemy(x, y):
    screen.blit(enemyImg, (x, y))

# Bullet function
def fire_bullet(x, y):
    global bulletState
    bulletState = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

# Collision function
def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX) ** 2 +
                         (enemyY - bulletY) ** 2)
    return distance < 27

# Main game loop
running = True
game_over = False

while running:

    screen.blit(background, (0, 0))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and bulletState == "ready" and not game_over:
                bulletX = playerX
                bulletY = playerY
                fire_bullet(bulletX, bulletY)

    keys = pygame.key.get_pressed()

    if not game_over:

        # Player movement
        if keys[pygame.K_LEFT]:
            playerX -= playerSpeed

        if keys[pygame.K_RIGHT]:
            playerX += playerSpeed

        if keys[pygame.K_UP]:
            playerY -= playerSpeed

        if keys[pygame.K_DOWN]:
            playerY += playerSpeed

        # Keep player inside screen
        playerX = max(0, min(playerX, 736))
        playerY = max(0, min(playerY, 436))

        # Bullet movement
        if bulletState == "fire":
            fire_bullet(bulletX, bulletY)
            bulletY -= bulletSpeedY

            if bulletY <= 0:
                bulletY = playerY
                bulletState = "ready"

        # Enemy movement
        for i in range(num_of_enemies):

            if enemyY[i] > 340:
                lives -= 1

                enemyX[i] = random.randint(0, 736)
                enemyY[i] = random.randint(50, 150)

                if lives <= 0:
                    game_over = True
                    break

            enemyX[i] += enemySpeedX[i]

            if enemyX[i] <= 0 or enemyX[i] >= 736:
                enemySpeedX[i] *= -1
                enemyY[i] += enemySpeedY[i]

            # Bullet collision
            if bulletState == "fire":
                collision = isCollision(enemyX[i], enemyY[i],
                                        bulletX, bulletY)

                if collision:
                    score += 1
                    bulletY = playerY
                    bulletState = "ready"

                    enemyX[i] = random.randint(0, 736)
                    enemyY[i] = random.randint(50, 150)

                    # Increase difficulty when enemy is hit
                    enemySpeedX[i] *= 1.2
                    level += 1

            enemy(enemyX[i], enemyY[i])

        # Display player and score
        player(playerX, playerY)
        show_score()
        show_lives()

        # Display level
        level_text = font.render("Level : " + str(level), True, (255, 255, 255))
        screen.blit(level_text, (650, 10))

    else:
        # Make all enemies disappear
        for i in range(num_of_enemies):
            enemyY[i] = 2000

        game_over_text()

    pygame.display.update()

pygame.quit()
