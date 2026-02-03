import pygame
import sys
import random

# Initialize pygame(maam- Pygame is made up of different modules (like graphics, sound, keyboard, mouse. pygame.init() goes through all those modules and initializes them so they’re ready to use.)
pygame.init()

# Screen settings (maam- the game windo setings)
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple 2D Game")

# Colors (maam- set the colors so we do not need to tell it again and again)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 0, 0)
GOLD = (255, 215, 0)

# Player settings (maam- the blue box codinates, movent speed, sise)
x, y = 300, 200
speed = 5
size = 40

# Enemy (red square) settings (maam- the red box codinates, movent speed, sise)
enemy_x, enemy_y = 100, 100
enemy_size = 40
enemy_speed_x, enemy_speed_y = 3, 3  # bouncing speed

# Coin settings (maam- the its codinates, movent speed, sise)
coin_size = 20
coins_collected = 0
total_coins = 20
coin_active = True
coin_x, coin_y = random.randint(0, WIDTH - coin_size), random.randint(0, HEIGHT - coin_size)

# Clock (need the time at which the game works or it will be to fast or slow)
clock = pygame.time.Clock()

# Game loop (need to end the badround proces in the game)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Controls (maam- the crontrols)
# Controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:  # Left
        x -= speed
    if keys[pygame.K_d]:  # Right
        x += speed
    if keys[pygame.K_w]:  # Up
        y -= speed
    if keys[pygame.K_s]:  # Down
        y += speed
 
    # Keep player inside the screen os odes ont get out
    if x < 0:
        x = 0
    if x + size > WIDTH:
        x = WIDTH - size
    if y < 0:
       y = 0
    if y + size > HEIGHT:
        y = HEIGHT - size
    # Enemy movement (bounce logic)
    enemy_x += enemy_speed_x
    enemy_y += enemy_speed_y

    if enemy_x <= 0 or enemy_x + enemy_size >= WIDTH:
        enemy_speed_x *= -1
    if enemy_y <= 0 or enemy_y + enemy_size >= HEIGHT:
        enemy_speed_y *= -1

    # Collision detection (if they colide game end)
    player_rect = pygame.Rect(x, y, size, size)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size)
    coin_rect = pygame.Rect(coin_x, coin_y, coin_size, coin_size)

    if player_rect.colliderect(enemy_rect):
        print("Game Over! The red square got you.")
        pygame.quit()
        sys.exit()

    # Coin collection (u said to add something the player can collected)
    if player_rect.colliderect(coin_rect):
        coins_collected += 1
        if coins_collected == total_coins:
            print("You Win! All coins collected ", "\U0001F389")
            pygame.quit()
            sys.exit()
        else:
            # Spawn next coin (maam- the coins should spawn one by one)
            coin_x, coin_y = random.randint(0, WIDTH - coin_size), random.randint(0, HEIGHT - coin_size)

    # Drawing (how they look)
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player_rect)  # Player
    pygame.draw.rect(screen, RED, enemy_rect)    # Enemy
    pygame.draw.rect(screen, GOLD, coin_rect)    # Coin

    # Display coin count (so that player knows how many coins did they colect)
    font = pygame.font.SysFont(None, 36) # create a font object
    text = font.render(f"Coins: {coins_collected}/{total_coins}", True, (0, 0, 0))
    screen.blit(text, (10, 10))

    pygame.display.update()
    clock.tick(60)#speed of the game to know more go on line