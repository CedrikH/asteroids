import random

import pygame.draw

from circleshape import CircleShape
from constants import SCREEN_HEIGHT, LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        dir1 = self.velocity.rotate(angle)
        dir2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        ast = Asteroid(self.position.x, self.position.y, new_radius)
        ast.velocity = dir1 * 1.2
        ast = Asteroid(self.position.x, self.position.y, new_radius)
        ast.velocity = dir2 * 1.2