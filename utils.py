import math
import random
import pygame


def distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def hit_wall(x, y, width, height, margin=10):
    return (
        x < margin or
        x > width - margin or
        y < margin or
        y > height - margin
    )

def hit_self(segments, min_size=20, min_dist=10):
    if len(segments) < min_size:
        return False

    head = segments[0]
    for seg in segments[6:]:
        if distance(head, seg) < min_dist:
            return True
    return False

def draw_pretty_background(screen):
    width, height = screen.get_size()
    top = (12, 12, 28)
    bottom = (32, 18, 52)

    for y in range(height):
        ratio = y / height
        r = int(top[0] * (1 - ratio) + bottom[0] * ratio)
        g = int(top[1] * (1 - ratio) + bottom[1] * ratio)
        b = int(top[2] * (1 - ratio) + bottom[2] * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (width, y))

    for _ in range(120):
        x = random.randint(0, width)
        y = random.randint(0, height)
        screen.set_at((x, y), (40, 40, 60))

