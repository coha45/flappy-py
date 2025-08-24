import pygame
from constants import *
from bird import Bird
from pipe import Pipe
import random
import json


def game():
    pygame.init()
    pygame.mixer.init()
    pygame.font.init()

    jump_sound = pygame.mixer.Sound("assets/audio/flap.mp3")
    die_sound = pygame.mixer.Sound("assets/audio/die.mp3")
    point_sound = pygame.mixer.Sound("assets/audio/point.mp3")

    font = pygame.font.SysFont("Arial", 36)
    large_font = pygame.font.SysFont("Arial", 72)

    (width, height) = (SCREEN_WIDTH, SCREEN_HEIGHT)
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Flappy Bird in Python")
    clock = pygame.time.Clock()

    player = Bird(100, 0, 50, 50)
    pipes = []
    running = True
    restart = False
    gameOver = False
    score = 0

    for i in range(999):
        height1 = random.randint(GAP_HEIGHT, height//2)
        height2 = height-(height1+GAP_HEIGHT)

        pipe1 = Pipe(width + i*PIPE_WIDTH*3, 0, height1)
        gap = Pipe(width + i*PIPE_WIDTH*3, height1, GAP_HEIGHT, True)
        pipe2 = Pipe(width + i*PIPE_WIDTH*3, height1+GAP_HEIGHT, height2)

        pipes.append([pipe1, gap, pipe2])

    while running:
        dt = clock.tick(FPS)/1000 # Delta Time
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE and not gameOver:
                    player.jump()
                    jump_sound.play()
                if event.key == pygame.K_r and gameOver:
                    restart = True
                    running = False
                
                
        screen.fill(BG_COLOR)

        for pipe_pair in pipes:
            for pipe in pipe_pair:
                pipe.draw(screen)
                if not gameOver:
                    pipe.update(dt)
                    if pipe.collides_with_player(player) and not pipe.has_collided:
                        if pipe.is_gap:
                            score += 1
                            point_sound.play()
                        elif not pipe.is_gap and not gameOver:
                            die_sound.play()
                            gameOver = True
                        pipe.has_collided = True

        if player.on_ground() and not gameOver:
            die_sound.play()
            gameOver = True

        player.update(dt)
        player.draw(screen)

        if gameOver:
            text = large_font.render(f"Your Score: {score}", True, (0, 0, 0))
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, text_rect)
        else:
            text = font.render(f"Score: {score}", True, (0, 0, 0))
            screen.blit(text, (10, 10))

        pygame.display.flip()

    return restart

if __name__ == "__main__":
    while True:
        restart = game()
        if not restart:
            break