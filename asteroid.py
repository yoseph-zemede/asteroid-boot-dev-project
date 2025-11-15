import pygame

from circleshape import CircleShape
from constants import LINE_WIDHT, ASTEROID_MIN_RADIUS
import random
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDHT)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # This asteroid always gets destroyed
        self.kill()

        # If too small, do not split
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log the event
        log_event("asteroid_split")

        # Pick a random split angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # Create 2 new velocity vectors rotated in opposite directions
        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)

        # New radius formula
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Create the two new smaller asteroids
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Make the new asteroids move faster (scale velocity by 1.2)
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2
