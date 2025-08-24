import pygame
from constants import *

class Pipe:
    def __init__(self, x, y, height, is_gap = False):
        self.x = x
        self.y = y
        self.height = height
        self.is_gap = is_gap
        self.has_collided = False
    def draw(self, surface):
        if not self.is_off_screen():
            if self.is_gap:
                color = BG_COLOR
            else:
                color = PIPE_COLOR
            pygame.draw.rect(surface, 
                            color, 
                            pygame.Rect(self.x, self.y, PIPE_WIDTH, self.height),
                            )
            if not self.is_gap:        
                pygame.draw.rect(surface, 
                                (0, 0, 0), 
                                pygame.Rect(self.x, self.y, PIPE_WIDTH, self.height),
                                width=2)        
    def update(self, dt):
        self.x += PIPE_SPEED * dt
    def is_off_screen(self):
        return self.x > SCREEN_WIDTH or self.x + PIPE_WIDTH < 0
    def collides_with_player(self, player):
        if self.is_gap:
           return (
                player.x < self.x+(self.x//2) + PIPE_WIDTH and
                player.x + player.width > self.x+(self.x//2) and
                player.y < self.y + self.height and
                player.y + player.height > self.y
            ) 
        else:
            return (
                player.x < self.x + PIPE_WIDTH and
                player.x + player.width > self.x and
                player.y < self.y + self.height and
                player.y + player.height > self.y
            )
