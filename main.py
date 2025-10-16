
import pygame
import sys

import random

def draw_pipes(screen, pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, (0, 255, 0), pipe)

def create_pipe(pipe_list):
    random_pipe_pos = random.choice(pipe_height)
    bottom_pipe = pygame.Rect(288, random_pipe_pos, 52, 320)
    top_pipe = pygame.Rect(288, random_pipe_pos - 450, 52, 320)
    pipe_list.extend((bottom_pipe, top_pipe))
    return pipe_list

def move_pipes(pipes):
    for pipe in pipes:
        pipe.centerx -= 2
    return pipes

def check_collision(pipes, bird):
    for pipe in pipes:
        if bird.colliderect(pipe):
            return False

    if bird.top <= -100 or bird.bottom >= 512:
        return False

    return True

def update_score(score, high_score):
    if score > high_score:
        high_score = score
    return high_score

def score_display(screen, game_font, score, high_score):
    score_surface = game_font.render(f'Score: {int(score)}', True, (255, 255, 255))
    score_rect = score_surface.get_rect(center=(144, 50))
    screen.blit(score_surface, score_rect)

    high_score_surface = game_font.render(f'High Score: {int(high_score)}', True, (255, 255, 255))
    high_score_rect = high_score_surface.get_rect(center=(144, 450))
    screen.blit(high_score_surface, high_score_rect)

def main():
    pygame.init()
    screen = pygame.display.set_mode((288, 512))
    pygame.display.set_caption("Flappy Bird")
    clock = pygame.time.Clock()
    game_font = pygame.font.Font(None, 40)

    bird_rect = pygame.Rect(50, 256, 34, 24)
    bird_movement = 0
    gravity = 0.25

    pipe_list = []
    global pipe_height
    pipe_height = [200, 300, 400]

    SPAWNPIPE = pygame.USEREVENT
    pygame.time.set_timer(SPAWNPIPE, 1200)

    game_active = True
    score = 0
    high_score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_active:
                    bird_movement = 0
                    bird_movement -= 6
                if event.key == pygame.K_SPACE and not game_active:
                    game_active = True
                    pipe_list.clear()
                    bird_rect.center = (50, 256)
                    bird_movement = 0
                    score = 0

            if event.type == SPAWNPIPE:
                pipe_list = create_pipe(pipe_list)

        screen.fill((0, 0, 0))  # Black background

        if game_active:
            bird_movement += gravity
            bird_rect.centery += bird_movement
            game_active = check_collision(pipe_list, bird_rect)

            pipe_list = move_pipes(pipe_list)
            draw_pipes(screen, pipe_list)

            score += 0.01
            score_display(screen, game_font, score, high_score)

            pygame.draw.rect(screen, (255, 255, 255), bird_rect)  # Draw the bird
        else:
            high_score = update_score(score, high_score)
            score_display(screen, game_font, score, high_score)

        pygame.display.update()
        clock.tick(120)

if __name__ == "__main__":
    main()
