import pygame
import random
import tkinter as tk

pygame.init()
screen = pygame.display.set_mode((700, 700))
pygame.display.set_caption("обгони машины и выживание")
clock = pygame.time.Clock()


class car:
    def __init__(self, color, speed):
        self.color = color
        self.speed = speed
        self.x = random.choice([450, 500, 550])
        self.y = random.randint(-300, -50)

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, 40, 50))


def start_click():
    score = 0
    enemies = [
        car((255, 0, 0), 3),
        car((0, 0, 255), 4),
        car((0, 255, 0), 5)
    ]

    font = pygame.font.SysFont("Arial", 100)
    score_font = pygame.font.SysFont("Arial", 40)

    b = 350
    a = 475

    for number in ["3", "2", "1"]:
        screen.fill((0, 0, 0))
        text = font.render(number, True, (255, 255, 255))
        screen.blit(text, (320, 280))
        pygame.display.flip()
        pygame.time.delay(1000)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            a -= 3
        if keys[pygame.K_RIGHT]:
            a += 3
        if keys[pygame.K_UP]:
            b -= 3
        if keys[pygame.K_DOWN]:
            b += 3

        if a < 50: a = 50
        if a > 610: a = 610
        if b < 0: b = 0
        if b > 650: b = 650
        if a < 450: a = 450
        if a < 240: a = 240

        screen.fill((0, 0, 0))

        for enemy in enemies:
            enemy.y += 4

            if enemy.y > 700:
                enemy.y = random.randint(-300, -50)
                enemy.x = random.choice([450, 500, 550, 600, 400])
                score += 1

            player_rect = pygame.Rect(a, b, 40, 50)
            enemy_rect = pygame.Rect(enemy.x, enemy.y, 40, 50)

            if player_rect.colliderect(enemy_rect):
                running = False

            enemy.draw()


        pygame.draw.rect(screen, (255, 255, 255), (320, 0, 50, 700))
        pygame.draw.rect(screen, (255, 255, 150), (240, 0, 50, 700))
        pygame.draw.rect(screen, (255, 255, 150), (400, 0, 50, 700))
        pygame.draw.rect(screen, (255, 255, 150), (650, 0, 50, 700))
        pygame.draw.rect(screen, (255, 255, 150), (0, 0, 50, 700))


        for y in range(30, 700, 100):
            pygame.draw.rect(screen, (255, 255, 255), (140, y, 10, 80))
            pygame.draw.rect(screen, (255, 255, 255), (545, y, 10, 80))


        pygame.draw.rect(screen, (255, 225, 120), (a, b, 40, 50))
        pygame.draw.rect(screen, (150, 220, 255), (a + 8, b + 8, 26, 18))


        text = score_font.render(f"Счёт: {score}", True, (255, 255, 255))
        screen.blit(text, (10, 10))

        pygame.display.flip()
        clock.tick(120)


    font = pygame.font.SysFont("Arial", 60)
    screen.fill((0, 0, 0))
    text = font.render("Игра окончена", True, (255, 0, 0))
    screen.blit(text, (180, 300))
    text2 = score_font.render(f"Счёт: {score}", True, (255, 255, 255))
    screen.blit(text2, (280, 400))
    pygame.display.flip()
    pygame.time.delay(2000)

    t.deiconify()


def ger():
    pygame.quit()
    t.destroy()


t = tk.Tk()
t.geometry("300x200")
t.title("меню")

tk.Button(t, text="запуск игры", command=start_click).pack()
tk.Button(t, text="выход", command=ger).pack()
tk.Button(t, text="рестарт", command=start_click).pack()

t.mainloop()