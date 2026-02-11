import random
from utils import distance
import random
import math

class SmallSnake:
    def __init__(self, width, height):
        self.x = random.randint(60, width - 60)
        self.y = random.randint(60, height - 60)
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(1.2, 2.2)
        self.segment_distance = 10

    def update(self, width, height):
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed

        if self.x < 40 or self.x > width - 40:
            self.angle = math.pi - self.angle
        if self.y < 40 or self.y > height - 40:
            self.angle = -self.angle

    def get_segments(self):
        tail_x = self.x - math.cos(self.angle) * self.segment_distance
        tail_y = self.y - math.sin(self.angle) * self.segment_distance
        return [(self.x, self.y), (tail_x, tail_y)]

    def draw(self, screen, pygame):
        head, tail = self.get_segments()

        pygame.draw.circle(screen, (255, 210, 120), (int(tail[0]), int(tail[1])), 4)
        pygame.draw.circle(screen, (255, 240, 180), (int(head[0]), int(head[1])), 6)

    def position(self):
        return (self.x, self.y)
