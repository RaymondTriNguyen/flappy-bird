
import pygame
import sys
import random

# Game Constants
SCREEN_WIDTH = 288
SCREEN_HEIGHT = 512
GRAVITY = 0.25
BIRD_FLAP_STRENGTH = 6.5
PIPE_SPEED = 3
PIPE_GAP = 175
PIPE_FREQUENCY = 1000  # milliseconds

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


class Bird(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((34, 24))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect(center=(50, SCREEN_HEIGHT // 2))
        self.movement = 0

    def update(self):
        self.movement += GRAVITY
        self.rect.centery += self.movement

    def flap(self):
        self.movement = 0
        self.movement -= BIRD_FLAP_STRENGTH


class Pipe(pygame.sprite.Sprite):

    def __init__(self, x, y, position):
        super().__init__()
        self.image = pygame.Surface((52, 320))
        self.image.fill((0, 255, 0))  # Green pipes
        self.rect = self.image.get_rect()
        if position == 1:  # Top pipe
            self.rect.bottomleft = (x, y - PIPE_GAP // 2)
        else:  # Bottom pipe
            self.rect.topleft = (x, y + PIPE_GAP // 2)

    def update(self):
        self.rect.centerx -= PIPE_SPEED
        if self.rect.right < 0:
            self.kill()

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Flappy Bird")
    clock = pygame.time.Clock()
    game_font = pygame.font.Font(None, 40)

    bird = Bird()
    all_sprites = pygame.sprite.Group()
    all_sprites.add(bird)

    pipes = pygame.sprite.Group()

    SPAWNPIPE = pygame.USEREVENT
    pygame.time.set_timer(SPAWNPIPE, PIPE_FREQUENCY)

    game_started = False
    game_active = True
    score = 0
    high_score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_started:
                    game_started = True
                if event.key == pygame.K_SPACE and game_active and game_started:
                    bird.flap()
                if event.key == pygame.K_SPACE and not game_active:
                    game_active = True
                    pipes.empty()
                    all_sprites.empty()
                    bird = Bird()
                    all_sprites.add(bird)
                    score = 0
                    bird.flap()

            if event.type == SPAWNPIPE and game_active and game_started:
                pipe_pos = random.randint(200, 400)
                top_pipe = Pipe(SCREEN_WIDTH, pipe_pos, 1)
                bottom_pipe = Pipe(SCREEN_WIDTH, pipe_pos, -1)
                pipes.add(top_pipe, bottom_pipe)
                all_sprites.add(top_pipe, bottom_pipe)

        screen.fill(BLACK)

        if not game_started:
            start_surface = game_font.render("Press Space to Start", True, WHITE)
            start_rect = start_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(start_surface, start_rect)

        elif game_active:
            all_sprites.update()
            all_sprites.draw(screen)

            if pygame.sprite.spritecollide(bird, pipes, False) or bird.rect.top < 0 or bird.rect.bottom >= SCREEN_HEIGHT:
                game_active = False

            # Score
            for pipe in pipes:
                if pipe.rect.centerx == bird.rect.centerx:
                    score += 0.5

            score_surface = game_font.render(str(int(score)), True, WHITE)
            score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, 50))
            screen.blit(score_surface, score_rect)

        else:
            if score > high_score:
                high_score = score

            game_over_surface = game_font.render("Game Over", True, WHITE)
            game_over_rect = game_over_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            screen.blit(game_over_surface, game_over_rect)

            high_score_surface = game_font.render(f"High Score: {int(high_score)}", True, WHITE)
            high_score_rect = high_score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            screen.blit(high_score_surface, high_score_rect)

            restart_surface = game_font.render("Press Space to Restart", True, WHITE)
            restart_rect = restart_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
            screen.blit(restart_surface, restart_rect)

        pygame.display.update()
        clock.tick(120)

if __name__ == "__main__":
    main()
