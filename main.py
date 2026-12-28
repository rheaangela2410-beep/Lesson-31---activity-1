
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

# Movement controls
move_left = False
move_right = False
move_up = False
move_down = False

# Enemy settings
num_of_enemies = 7

enemyX = []
enemyY = []
enemySpeedX = []
enemySpeedY = []

# Create seven enemies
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

# Score and level
score = 0
level = 1

font = pygame.font.Font(None, 36)

# Display score
def show_score():
    score_text = font.render("Score : " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

# Display level
def show_level():
    level_text = font.render("Level : " + str(level), True, (255, 255, 255))
    screen.blit(level_text, (650, 10))

# Display game over
def game_over_text():
    game_over = font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(game_over, (300, 250))

# Display player
def player(x, y):
    screen.blit(playerImg, (x, y))

# Display enemy
def enemy(x, y):
    screen.blit(enemyImg, (x, y))

# Fire bullet
def fire_bullet(x, y):
    screen.blit(bulletImg, (x + 16, y + 10))

# Check collision
def isCollision(x1, y1, x2, y2, distance_limit):
    distance = math.sqrt((x1 - x2) ** 2 +
                         (y1 - y2) ** 2)

    return distance < distance_limit

running = True
game_over = False

while running:

    screen.blit(background, (0, 0))

    # Check events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # KEYDOWN controls
        if event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_LEFT:
                move_left = True

            if event.key == pygame.K_RIGHT:
                move_right = True

            if event.key == pygame.K_UP:
                move_up = True

            if event.key == pygame.K_DOWN:
                move_down = True

            # Shoot using SPACEBAR
            if event.key == pygame.K_SPACE and bulletState == "ready":
                bulletX = playerX
                bulletY = playerY
                bulletState = "fire"

        # KEYUP controls
        if event.type == pygame.KEYUP:

            if event.key == pygame.K_LEFT:
                move_left = False

            if event.key == pygame.K_RIGHT:
                move_right = False

            if event.key == pygame.K_UP:
                move_up = False

            if event.key == pygame.K_DOWN:
                move_down = False

    if not game_over:

        if move_left:
            playerX -= playerSpeed

        if move_right:
            playerX += playerSpeed

        if move_up:
            playerY -= playerSpeed

        if move_down:
            playerY += playerSpeed

        playerX = max(0, min(playerX, 736))
        playerY = max(0, min(playerY, 436))

        if bulletState == "fire":

            fire_bullet(bulletX, bulletY)
            bulletY -= bulletSpeedY

            if bulletY <= 0:
                bulletState = "ready"
                bulletY = playerY

        for i in range(num_of_enemies):

            # Check game over
            if enemyY[i] > 340:
                game_over = True
                break

            # Move enemy horizontally
            enemyX[i] += enemySpeedX[i]

            # Change direction and move down
            if enemyX[i] <= 0 or enemyX[i] >= 736:
                enemySpeedX[i] *= -1
                enemyY[i] += enemySpeedY[i]

            # Check bullet collision
            if bulletState == "fire":
                collision = isCollision(
                    enemyX[i], enemyY[i],
                    bulletX, bulletY, 35
                )

                if collision:

                    score += 1
                    level += 1

                    # Increase enemy speed
                    enemySpeedX[i] *= 1.2

                    # Respawn enemy
                    enemyX[i] = random.randint(0, 736)
                    enemyY[i] = random.randint(50, 150)

                    bulletState = "ready"
                    bulletY = playerY

            # Check player collision
            collision = isCollision(
                playerX, playerY,
                enemyX[i], enemyY[i], 50
            )
            if collision:
                score += 1
                level += 1
                enemyX[i] = random.randint(0, 736)
                enemyY[i] = random.randint(50, 150)
            enemy(enemyX[i], enemyY[i])

        if not game_over:
            player(playerX, playerY)

        show_score()
        show_level()

    else:

        for i in range(num_of_enemies):
            enemyY[i] = 2000

        # Display GAME OVER
        game_over_text()

    pygame.display.update()

pygame.quit()
