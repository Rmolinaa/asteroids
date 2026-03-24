from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        surface = screen
        color = "white"
        position = self.position
        radius = self.radius
        line_with = LINE_WIDTH
        pygame.draw.circle(surface, color, position, radius, line_with)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)

            vec_a = self.velocity.rotate(random_angle)
            vec_b = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_a.velocity = vec_a * 1.2

            asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_b.velocity = vec_b * 1.2
