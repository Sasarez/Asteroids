import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
class Asteroid (CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen, color="white"):
        pygame.draw.circle(
            screen,
            color,
            (int(self.position.x), int(self.position.y)),
            self.radius,
            LINE_WIDTH
            )
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        log_event("asteroid_split")
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        rotation = random.uniform(20, 50) 
        velocity1 = self.velocity.rotate(rotation) * 1.2
        velocity2 = self.velocity.rotate(-rotation) * 1.2
        newradius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, newradius)
        asteroid1.velocity = velocity1
        asteroid2 = Asteroid(self.position.x, self.position.y, newradius)
        asteroid2.velocity = velocity2

        
