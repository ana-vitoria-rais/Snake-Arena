from utils import distance
import math

class Snake:
    def __init__(self, x, y):
        self.segments = [
            (x, y),
            (x - 10, y),
            (x - 20, y),
            (x - 30, y),
            (x - 40, y),
            (x - 50, y),
        ]
        self.max_speed = 8

    def update(self, target):
        if target is None:
            return

        head_x, head_y = self.segments[0]
        tx, ty = target

        dx = tx - head_x
        dy = ty - head_y
        dist = max(distance((head_x, head_y), (tx, ty)), 1)

        speed = min(dist * 0.2, self.max_speed)

        nx = head_x + dx / dist * speed
        ny = head_y + dy / dist * speed

        self.segments.insert(0, (nx, ny))
        self.segments.pop()

    def grow(self, amount=3):
        for _ in range(amount):
            self.segments.append(self.segments[-1])

    def draw(self, screen, pygame):
        total = len(self.segments)

        for i, seg in enumerate(self.segments):
            ratio = i / total
            color = (
                int(20 + 40 * ratio),
                int(200 - 120 * ratio),
                int(90 + 60 * ratio),
            )
            radius = 11 if i == 0 else 8
            pygame.draw.circle(
                screen,
                color,
                (int(seg[0]), int(seg[1])),
                radius
            )

        if len(self.segments) > 1:
            head = self.segments[0]
            neck = self.segments[1]

            dx = head[0] - neck[0]
            dy = head[1] - neck[1]
            angle = math.atan2(dy, dx)

            eye_offset = 4
            eye_dx = math.cos(angle + math.pi/2) * eye_offset
            eye_dy = math.sin(angle + math.pi/2) * eye_offset
