from constants import *
import pygame

class Bird:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = 0
    def draw(self, surface):
        pygame.draw.rect(surface, 
                         BIRD_COLOR, 
                         pygame.Rect(self.x, self.y, self.width, self.height),)
        pygame.draw.rect(surface, 
                         (0, 0, 0), 
                         pygame.Rect(self.x, self.y, self.width, self.height),
                         width=2)
    def update(self, dt):
        self.velocity += GRAVITY * dt
        self.y += self.velocity * dt
        if self.on_ground():
            self.y = SCREEN_HEIGHT-self.height
    def jump(self):
        self.velocity = JUMP_POWER
    def on_ground(self):
        return self.y + self.height >= SCREEN_HEIGHT