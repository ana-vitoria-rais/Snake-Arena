import pygame
import random

from vision import FingerTracker
from snake import Snake
from npcs import SmallSnake
from utils import hit_wall, distance, draw_pretty_background

WIDTH, HEIGHT = 800, 600
FPS = 30

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake CV Vision")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 26)

tracker = FingerTracker()
snake = Snake(WIDTH // 2, HEIGHT // 2)

smalls = [SmallSnake(WIDTH, HEIGHT) for _ in range(5)]

enemies = [
    {
        "pos": [random.randint(40, WIDTH-40), random.randint(40, HEIGHT-40)],
        "vel": [random.choice([-2, 2]), random.choice([-2, 2])]
    }
    for _ in range(4)
]

walls = [
    {
        "rect": pygame.Rect(
            random.randint(100, WIDTH-150),
            random.randint(100, HEIGHT-150),
            random.randint(40, 80),
            14
        ),
        "vel": [random.choice([-2, 2]), random.choice([-2, 2])]
    }
    for _ in range(5)
]

particles = []

game_over = False
score = 0
life = 100
running = True

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                snake = Snake(WIDTH // 2, HEIGHT // 2)
                smalls = [SmallSnake(WIDTH, HEIGHT) for _ in range(5)]
                enemies = [
                    {
                        "pos": [random.randint(40, WIDTH-40), random.randint(40, HEIGHT-40)],
                        "vel": [random.choice([-2, 2]), random.choice([-2, 2])]
                    }
                    for _ in range(4)
                ]
                walls = [
                    {
                        "rect": pygame.Rect(
                            random.randint(100, WIDTH-150),
                            random.randint(100, HEIGHT-150),
                            random.randint(40, 80),
                            14
                        ),
                        "vel": [random.choice([-2, 2]), random.choice([-2, 2])]
                    }
                    for _ in range(5)
                ]
                particles.clear()
                score = 0
                life = 100
                game_over = False

    if not game_over:
        finger = tracker.get_finger_position(WIDTH, HEIGHT)
        snake.update(finger)

        head_x, head_y = snake.segments[0]

        if hit_wall(head_x, head_y, WIDTH, HEIGHT):
            game_over = True

        for s in smalls[:]:
            s.update(WIDTH, HEIGHT)
            if distance((head_x, head_y), s.position()) < 16:
                snake.grow()
                score += 1
                smalls.remove(s)
                smalls.append(SmallSnake(WIDTH, HEIGHT))
                smalls.append(SmallSnake(WIDTH, HEIGHT))

                for _ in range(10):
                    v = pygame.math.Vector2(1, 0)
                    v.rotate_ip(random.randint(0, 360))
                    v.scale_to_length(2)
                    particles.append([head_x, head_y, v, 18])

        for e in enemies:
            e["pos"][0] += e["vel"][0]
            e["pos"][1] += e["vel"][1]

            if e["pos"][0] < 20 or e["pos"][0] > WIDTH-20:
                e["vel"][0] *= -1
            if e["pos"][1] < 20 or e["pos"][1] > HEIGHT-20:
                e["vel"][1] *= -1

            if distance((head_x, head_y), e["pos"]) < 18:
                life -= 1
                e["vel"][0] *= -1
                e["vel"][1] *= -1

        head_rect = pygame.Rect(head_x-6, head_y-6, 12, 12)

        for w in walls:
            w["rect"].x += w["vel"][0]
            w["rect"].y += w["vel"][1]

            if w["rect"].left < 0 or w["rect"].right > WIDTH:
                w["vel"][0] *= -1
            if w["rect"].top < 0 or w["rect"].bottom > HEIGHT:
                w["vel"][1] *= -1

            if head_rect.colliderect(w["rect"]):
                life -= 2
                w["vel"][0] *= -1
                w["vel"][1] *= -1

        if life <= 0:
            game_over = True

    draw_pretty_background(screen)

    for p in particles[:]:
        p[0] += p[2].x
        p[1] += p[2].y
        p[3] -= 1
        if p[3] <= 0:
            particles.remove(p)
        else:
            pygame.draw.circle(screen, (140, 240, 180),
                               (int(p[0]), int(p[1])), 3)

    for e in enemies:
        pygame.draw.circle(screen, (220, 70, 70),
                           (int(e["pos"][0]), int(e["pos"][1])), 8)

    for w in walls:
        pygame.draw.rect(screen, (180, 180, 200), w["rect"], border_radius=6)

    snake.draw(screen, pygame)
    for s in smalls:
        s.draw(screen, pygame)

    screen.blit(font.render(f"SCORE {score}", True, (230, 230, 230)), (20, 20))
    screen.blit(font.render(f"LIFE {life}", True, (255, 120, 120)), (20, 50))

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(160)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        box_w, box_h = 420, 200
        box_x = WIDTH//2 - box_w//2
        box_y = HEIGHT//2 - box_h//2

        pygame.draw.rect(screen, (30, 30, 50),
                         (box_x, box_y, box_w, box_h), border_radius=16)
        pygame.draw.rect(screen, (90, 90, 130),
                         (box_x, box_y, box_w, box_h), 2, border_radius=16)

        title = font.render("GAME OVER", True, (255, 90, 90))
        tip = font.render("Pressione R para reiniciar", True, (200, 200, 220))

        screen.blit(title, (WIDTH//2 - title.get_width()//2, box_y + 40))
        screen.blit(tip, (WIDTH//2 - tip.get_width()//2, box_y + 110))

    pygame.display.flip()

tracker.release()
pygame.quit()
