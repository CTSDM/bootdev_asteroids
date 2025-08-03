import pygame
import random
import circleshape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        random_angle = random.uniform(20, 50)
        vectors_new_asteroids = [
            self.velocity.rotate(random_angle),
            self.velocity.rotate(-random_angle),
        ]
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroids = []
        for i in range(len(vectors_new_asteroids)):
            asteroids.append(Asteroid(self.position.x, self.position.y, new_radius))
            asteroids[i].velocity = vectors_new_asteroids[i] * 1.2

    def update(self, dt):
        self.position += self.velocity * dt

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
