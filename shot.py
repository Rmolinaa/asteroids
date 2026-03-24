from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        surface = screen
        color = "red"
        line_width = LINE_WIDTH
        pygame.draw.circle(surface, color, self.position, self.radius, line_width)

    def update(self, dt):
        self.position += self.velocity * dt
