import random
import pygame

from scripts.ship import ship
from scripts.enemy import enemy

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Game")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)

ship_image = pygame.image.load("data/ship.png")
ship_image.set_colorkey((255, 255, 255))

my_ship = ship(ship_image, [400, 300], [0, 0])

enemies = []
for i in range(5):
    enemies.append(enemy([random.randint(10, 740), random.randint(-500, -50)], [0, 4]))

bullets = []

movement = [False, False, False, False]
is_shooting = False

score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                movement[0] = True
            if event.key == pygame.K_RIGHT:
                movement[1] = True
            if event.key == pygame.K_DOWN:
                movement[2] = True
            if event.key == pygame.K_LEFT:
                movement[3] = True
            if event.key == pygame.K_SPACE:
                is_shooting = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                movement[0] = False
            if event.key == pygame.K_RIGHT:
                movement[1] = False
            if event.key == pygame.K_DOWN:
                movement[2] = False
            if event.key == pygame.K_LEFT:
                movement[3] = False
            if event.key == pygame.K_SPACE:
                is_shooting = False

    screen.fill((0, 0, 0))

    if random.randint(1, 400) == 1:
        enemies.append(enemy([random.randint(10, 740), random.randint(-500, -50)], [0, 4]))

    if movement[0]: # up
        my_ship.speed[1] -= 1
    if movement[1]: # right
        my_ship.speed[0] += 1
    if movement[2]: # down
        my_ship.speed[1] += 1
    if movement[3]: # left
        my_ship.speed[0] -= 1
    
    my_ship.move()
    my_ship.render(screen)

    my_ship.cooldown += 1
    if is_shooting:
        if my_ship.cooldown > 60:
            bullets.append([my_ship.position[0] + 13, my_ship.position[1] + 3])
            my_ship.cooldown = 0

    for bullet in bullets.copy():
        bullet[1] -= 10
        if bullet[1] < -10:
            bullets.remove(bullet)

    for bullet in bullets:
        pygame.draw.rect(screen, (255, 255, 0), (bullet[0], bullet[1], 5, 5))

    for e in enemies:
        e.move()
        if e.position[1] > 600:
            e.position[1] = -20
            e.position[0] = random.randint(10, 740)
        e.render(screen)

    for e in enemies.copy():
        for bullet in bullets.copy():
            if (bullet[0] > e.position[0] and bullet[0] < e.position[0] + 50) and (bullet[1] > e.position[1] and bullet[1] < e.position[1] + 50):
                enemies.remove(e)
                bullets.remove(bullet)
                score += 1
                break

    for e in enemies.copy():
        if (my_ship.position[0] > e.position[0] - 26 and my_ship.position[0] < e.position[0] + 50) and (my_ship.position[1] > e.position[1] - 40 and my_ship.position[1] < e.position[1] + 50):
            enemies.remove(e)
            my_ship.health -= 1
            if my_ship.health <= 0:
                pygame.quit()

    text = font.render("Health: " + str(my_ship.health), True, (255,255,255))
    screen.blit(text, (670, 10))

    text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.update()
    clock.tick(60)