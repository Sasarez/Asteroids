from circleshape import CircleShape
from constants import SHOT_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT
import pygame

class Shot(CircleShape):
    def __init__(self, position_x, position_y, velocity):
        super().__init__(position_x, position_y, SHOT_RADIUS)
        self.velocity = velocity
    
    def update(self, dt):
        self.position += self.velocity * dt
        # Remove the shot if it goes off-screen
        if (self.position.x < 0 or self.position.x > SCREEN_WIDTH or
            self.position.y < 0 or self.position.y > SCREEN_HEIGHT):
            self.kill()
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "yellow",
            (int(self.position.x), int(self.position.y)),
            self.radius
        )